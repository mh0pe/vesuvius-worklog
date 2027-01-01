#!/usr/bin/env python3
"""Convert publication-cleared Markdown preprints in ``papers/`` to LaTeX and PDF.

Uses only the Python 3.12 standard library. LaTeX output targets ``XeLaTeX`` with
DejaVu Unicode fonts (supporting Greek letters, accented Latin names, math arrows,
and superscripts/subscripts used across the manuscripts) and ``longtable`` with
width-bounded columns so wide numeric tables never clip past the right margin.

Usage::

    python3 scripts/build_preprints.py                 # generate papers/latex/*.tex
    python3 scripts/build_preprints.py --compile-pdf   # also compile papers/pdf/*.pdf
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PAPERS_DIR = REPO_ROOT / "papers"
GITHUB_BLOB_BASE = "https://github.com/mh0pe/vesuvius-worklog/blob/main"
DEFAULT_SOURCE_DATE_EPOCH = "1798761600"  # 2027-01-01T00:00:00Z

_LATEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "#": r"\#",
    "^": r"\textasciicircum{}",
    "_": r"\_",
    "%": r"\%",
    "~": r"\textasciitilde{}",
}

# Unicode superscripts/subscripts mapped to LaTeX scripts for crisp typography
# across every font size without relying on glyph fallback.
_SCRIPT_REPLACEMENTS = {
    "²": r"\textsuperscript{2}",
    "³": r"\textsuperscript{3}",
    "⁶": r"\textsuperscript{6}",
    "⁷": r"\textsuperscript{7}",
    "⁸": r"\textsuperscript{8}",
    "⁻": r"\textsuperscript{-}",
    "₂": r"\textsubscript{2}",
}

_INLINE_TOKEN_RE = re.compile(
    r"`(?P<code>[^`]+)`"
    r"|\[(?P<ltext>[^\]]+)\]\((?P<lurl>[^)\s]+)\)"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|(?<!\*)\*(?P<italic>[^*\n]+?)\*(?!\*)"
    r"|(?P<url>https?://[^\s<>\)\]]+)"
)


def escape_latex(text: str) -> str:
    """Escape LaTeX special characters and normalize Unicode script glyphs."""
    out: list[str] = []
    for ch in text:
        if ch in _LATEX_ESCAPES:
            out.append(_LATEX_ESCAPES[ch])
        elif ch in _SCRIPT_REPLACEMENTS:
            out.append(_SCRIPT_REPLACEMENTS[ch])
        else:
            out.append(ch)
    return "".join(out)


_URL_ESCAPES = str.maketrans({
    "\\": r"\%5C",
    "%": r"\%",
    "#": r"\#",
    "_": r"\_",
})


def escape_url(url: str) -> str:
    """Escape characters that break ``\\href`` or ``\\url`` arguments."""
    return url.translate(_URL_ESCAPES)


def escape_code(text: str) -> str:
    """Escape inline code for ``\\texttt{...}`` with soft wrap opportunities."""
    escaped = escape_latex(text)
    escaped = escaped.replace("/", r"/\allowbreak{}").replace(r"\_", r"\_\allowbreak{}")
    return rf"\texttt{{{escaped}}}"


def resolve_url(raw_url: str) -> str:
    """Resolve repo-relative Markdown links to canonical GitHub blob URLs."""
    if raw_url.startswith(("http://", "https://", "mailto:")):
        return raw_url
    cleaned = raw_url.lstrip("./")
    if raw_url.startswith("../"):
        cleaned = raw_url[3:]
        return f"{GITHUB_BLOB_BASE}/{cleaned}"
    return f"{GITHUB_BLOB_BASE}/papers/{cleaned}"


def render_inline(text: str) -> str:
    """Convert inline Markdown spans (code, links, bold, italic, bare URLs) to LaTeX."""
    parts: list[str] = []
    pos = 0
    for match in _INLINE_TOKEN_RE.finditer(text):
        if match.start() > pos:
            parts.append(escape_latex(text[pos : match.start()]))
        if match.group("code") is not None:
            parts.append(escape_code(match.group("code")))
        elif match.group("ltext") is not None:
            label = render_inline(match.group("ltext"))
            target = resolve_url(match.group("lurl"))
            parts.append(rf"\href{{{escape_url(target)}}}{{{label}}}")
        elif match.group("bold") is not None:
            parts.append(rf"\textbf{{{render_inline(match.group('bold'))}}}")
        elif match.group("italic") is not None:
            parts.append(rf"\textit{{{render_inline(match.group('italic'))}}}")
        elif match.group("url") is not None:
            raw_url = match.group("url")
            trailing = ""
            while raw_url and raw_url[-1] in ".,;:":
                trailing = raw_url[-1] + trailing
                raw_url = raw_url[:-1]
            parts.append(rf"\url{{{escape_url(raw_url)}}}{escape_latex(trailing)}")
        pos = match.end()
    if pos < len(text):
        parts.append(escape_latex(text[pos:]))
    return "".join(parts)


def split_table_row(line: str) -> list[str]:
    """Split a Markdown pipe-table row into stripped cell strings."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_table_separator(line: str) -> bool:
    """Return True if ``line`` is a valid Markdown table alignment delimiter row."""
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = split_table_row(stripped)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def parse_alignments(line: str) -> list[str]:
    """Parse ``l``, ``c``, or ``r`` column alignment codes from a separator row."""
    aligns: list[str] = []
    for cell in split_table_row(line):
        if cell.startswith(":") and cell.endswith(":"):
            aligns.append("c")
        elif cell.endswith(":"):
            aligns.append("r")
        else:
            aligns.append("l")
    return aligns


def compute_col_widths(rows: list[list[str]], n_cols: int) -> list[float]:
    """Compute proportional ``p{<w>\\textwidth}`` fractions safe for wide tables."""
    # Reserve space for 2 * tabcolsep * n_cols so neighboring columns never touch.
    if n_cols >= 8:
        usable = 0.87
        char_factor = 0.0082
    elif n_cols >= 6:
        usable = 0.90
        char_factor = 0.0090
    else:
        usable = 0.94
        char_factor = 0.0100
    weights: list[float] = []
    mins: list[float] = []
    for col in range(n_cols):
        texts = [re.sub(r"[`*_]", "", r[col]) for r in rows if col < len(r)]
        max_len = max((len(t) for t in texts), default=4)
        longest_word = max(
            (len(w) for t in texts for w in re.split(r"[\s/]+", t) if w),
            default=4,
        )
        # Keep minimum width large enough for the longest unbreakable word (capped).
        mins.append(min(max(longest_word, 4), 16) * char_factor)
        weights.append(min(max(max_len, 5), 42) ** 0.72)
    total = sum(weights) or 1.0
    widths = [max(usable * w / total, m) for w, m in zip(weights, mins)]
    scale = usable / sum(widths)
    return [w * scale for w in widths]


def render_table(header: list[str], align_line: str, body_rows: list[list[str]]) -> str:
    """Render a Markdown table as a width-bounded ``longtable`` with ``booktabs``."""
    n_cols = len(header)
    aligns = parse_alignments(align_line)
    while len(aligns) < n_cols:
        aligns.append("l")
    padded_rows = [header] + [r + [""] * (n_cols - len(r)) for r in body_rows]
    widths = compute_col_widths(padded_rows, n_cols)

    col_specs: list[str] = []
    for idx in range(n_cols):
        al = aligns[idx]
        if al == "r":
            prefix = r">{\raggedleft\arraybackslash}"
        elif al == "c":
            prefix = r">{\centering\arraybackslash}"
        else:
            prefix = r">{\raggedright\arraybackslash}"
        col_specs.append(f"{prefix}p{{{widths[idx]:.4f}\\textwidth}}")

    if n_cols >= 8:
        font_cmd = r"\fontsize{6.8}{8.4}\selectfont"
        tabcolsep = "4pt"
    elif n_cols >= 7:
        font_cmd = r"\scriptsize"
        tabcolsep = "4pt"
    else:
        font_cmd = r"\footnotesize"
        tabcolsep = "5pt"
    lines = [
        "{",
        font_cmd,
        r"\sloppy",
        rf"\setlength{{\tabcolsep}}{{{tabcolsep}}}",
        r"\renewcommand{\arraystretch}{1.18}",
        rf"\begin{{longtable}}{{{''.join(col_specs)}}}",
        r"\toprule",
        " & ".join(rf"\textbf{{{render_inline(c)}}}" for c in header) + r" \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        " & ".join(rf"\textbf{{{render_inline(c)}}}" for c in header) + r" \\",
        r"\midrule",
        r"\endhead",
        r"\bottomrule",
        r"\endlastfoot",
    ]
    for row in body_rows:
        padded = row[:n_cols] + [""] * max(0, n_cols - len(row))
        lines.append(" & ".join(render_inline(c) for c in padded) + r" \\")
    lines.append(r"\end{longtable}")
    lines.append("}")
    return "\n".join(lines)


def _preamble(title: str, subtitle: str) -> str:
    pdf_title = escape_latex(title)
    return "\n".join(
        [
            r"% Generated deterministically from Markdown by scripts/build_preprints.py.",
            r"% Compile twice with: xelatex -interaction=nonstopmode -halt-on-error <file>.tex",
            r"\documentclass[11pt,a4paper]{article}",
            "",
            r"\usepackage[margin=0.8in]{geometry}",
            r"\usepackage{fontspec}",
            r"\setmainfont{DejaVu Serif}",
            r"\setsansfont{DejaVu Sans}",
            r"\setmonofont{DejaVu Sans Mono}[Scale=0.86]",
            r"\usepackage{setspace}",
            r"\setstretch{1.15}",
            r"\usepackage{amsmath,amssymb}",
            r"\usepackage{booktabs}",
            r"\usepackage{longtable}",
            r"\usepackage{array}",
            r"\usepackage{enumitem}",
            r"\usepackage{xcolor}",
            r"\usepackage{xurl}",
            r"\usepackage[colorlinks=true,linkcolor=black,citecolor=black,urlcolor=blue]{hyperref}",
            "",
            r"\definecolor{notebg}{RGB}{244,246,249}",
            r"\definecolor{noteborder}{RGB}{100,120,145}",
            r"\setlength{\parindent}{0pt}",
            r"\setlength{\parskip}{5.5pt}",
            r"\setlength{\emergencystretch}{2.5em}",
            r"\setlist{topsep=3pt,itemsep=2pt,parsep=1pt}",
            r"\hypersetup{",
            r"  pdfauthor={Madison Steiner (mh0pe)},",
            rf"  pdftitle={{{pdf_title}}}",
            r"}",
            "",
            r"\begin{document}",
            r"\begin{center}",
            rf"{{\Large\bfseries {render_inline(title)}}}\par\vspace{{6pt}}",
            r"{\normalsize Madison Steiner (\texttt{mh0pe})}\par\vspace{3pt}",
            rf"{{\small\textit{{{render_inline(subtitle)}}}}}",
            r"\end{center}",
            r"\vspace{4pt}",
            "",
        ]
    )


def convert_markdown_to_latex(md_text: str, stem: str = "preprint") -> str:
    """Convert one preprint Markdown document into standalone XeLaTeX source."""
    lines = md_text.splitlines()
    title = stem
    subtitle = "Research preprint · Not peer reviewed · Prepared with AI agents under author direction"
    start_idx = 0

    for idx, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            start_idx = idx + 1
            break

    # Capture subtitle and drop the Markdown-only format navigation bar.
    while start_idx < len(lines):
        stripped = lines[start_idx].strip()
        if not stripped:
            start_idx += 1
            continue
        if stripped.startswith(("*Research preprint", "*Preprint")):
            subtitle = stripped.strip("*")
            start_idx += 1
            continue
        if stripped.startswith("*Formats:"):
            start_idx += 1
            continue
        break

    out: list[str] = [_preamble(title, subtitle)]
    i = start_idx
    in_abstract = False
    abstract_open = False

    def close_abstract() -> None:
        nonlocal in_abstract, abstract_open
        if abstract_open:
            out.append(r"\end{abstract}")
            out.append("")
            abstract_open = False
        in_abstract = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        fence_m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_m:
            marker = fence_m.group(1)
            fchar, flen = marker[0], len(marker)
            i += 1
            code_lines: list[str] = []
            while i < len(lines):
                if re.match(rf"^\s*{re.escape(fchar)}{{{flen},}}\s*$", lines[i]):
                    i += 1
                    break
                code_lines.append(lines[i])
                i += 1
            out.append(r"{\small\begin{verbatim}")
            out.extend(code_lines)
            out.append(r"\end{verbatim}}")
            out.append("")
            continue

        # Horizontal rule
        if re.fullmatch(r"[-*_]{3,}", stripped):
            out.append(r"\vspace{4pt}\hrule\vspace{6pt}")
            out.append("")
            i += 1
            continue

        # Headings
        if stripped.startswith("## "):
            heading = stripped[3:].strip()
            close_abstract()
            if heading.lower() == "abstract":
                out.append(r"\begin{abstract}\noindent")
                in_abstract = True
                abstract_open = True
            else:
                out.append(rf"\section*{{{render_inline(heading)}}}")
                out.append("")
            i += 1
            continue

        if stripped.startswith("### "):
            close_abstract()
            out.append(rf"\subsection*{{{render_inline(stripped[4:].strip())}}}")
            out.append("")
            i += 1
            continue

        if stripped.startswith("#### "):
            close_abstract()
            out.append(rf"\subsubsection*{{{render_inline(stripped[5:].strip())}}}")
            out.append("")
            i += 1
            continue

        # Blockquote (e.g. Public Preprint Scope Note)
        if stripped.startswith(">"):
            q_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(r"\noindent\fcolorbox{noteborder}{notebg}{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\small")
            out.append(render_inline(" ".join(q_lines)))
            out.append(r"}}\par\vspace{6pt}")
            out.append("")
            continue

        # Pipe table
        if "|" in stripped and i + 1 < len(lines) and is_table_separator(lines[i + 1]):
            header = split_table_row(line)
            align_line = lines[i + 1]
            i += 2
            body_rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                body_rows.append(split_table_row(lines[i]))
                i += 1
            out.append(render_table(header, align_line, body_rows))
            out.append("")
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items: list[str] = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip(), count=1))
                i += 1
            out.append(r"\begin{itemize}")
            for item in items:
                out.append(rf"  \item {render_inline(item)}")
            out.append(r"\end{itemize}")
            out.append("")
            continue

        # Ordered list (used for numbered methods and References)
        if re.match(r"^\d+\.\s+", stripped):
            items_ord: list[tuple[str, str]] = []
            while i < len(lines):
                m_ord = re.match(r"^(\d+)\.\s+(.*)$", lines[i].strip())
                if not m_ord:
                    break
                items_ord.append((m_ord.group(1), m_ord.group(2)))
                i += 1
            out.append(r"\begin{enumerate}[label=\arabic*.,leftmargin=2em]")
            for num, item in items_ord:
                out.append(rf"  \item[{num}.] {render_inline(item)}")
            out.append(r"\end{enumerate}")
            out.append("")
            continue

        # Paragraph (collect contiguous plain lines)
        para_lines: list[str] = []
        while i < len(lines):
            cur = lines[i].strip()
            if (
                not cur
                or cur.startswith(("#", ">", "|"))
                or re.match(r"^[-*]\s+", cur)
                or re.match(r"^\d+\.\s+", cur)
                or re.match(r"^\s*(`{3,}|~{3,})", lines[i])
                or re.fullmatch(r"[-*_]{3,}", cur)
            ):
                break
            para_lines.append(cur)
            i += 1
        para_text = " ".join(para_lines)
        if in_abstract and para_text.startswith("**Keywords**"):
            out.append(r"\par\vspace{6pt}\noindent " + render_inline(para_text))
            close_abstract()
        else:
            out.append(render_inline(para_text))
            out.append("")

    close_abstract()
    out.append(r"\end{document}")
    out.append("")
    return "\n".join(out)


def compile_tex_to_pdf(tex_path: Path, pdf_path: Path) -> None:
    """Compile ``tex_path`` to ``pdf_path`` via two ``xelatex`` passes."""
    if shutil.which("xelatex") is None:
        raise RuntimeError("xelatex not found on PATH")
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env["SOURCE_DATE_EPOCH"] = DEFAULT_SOURCE_DATE_EPOCH
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name]
    with tempfile.TemporaryDirectory(prefix="preprint_build_") as tmp:
        tmp_dir = Path(tmp)
        work_tex = tmp_dir / tex_path.name
        shutil.copy2(tex_path, work_tex)
        for _ in range(2):
            proc = subprocess.run(
                cmd,
                cwd=tmp_dir,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                check=False,
            )
            if proc.returncode != 0:
                tail = "\n".join(proc.stdout.splitlines()[-40:])
                raise RuntimeError(f"xelatex failed for {tex_path.name}:\n{tail}")
        log_path = tmp_dir / f"{tex_path.stem}.log"
        if log_path.exists():
            log_text = log_path.read_text(encoding="utf-8", errors="replace")
            missing = [ln for ln in log_text.splitlines() if "Missing character: There is no" in ln]
            if missing:
                raise RuntimeError(
                    f"Missing glyphs in {tex_path.name}:\n" + "\n".join(missing[:10])
                )
        built_pdf = tmp_dir / f"{tex_path.stem}.pdf"
        if not built_pdf.exists() or not built_pdf.read_bytes().startswith(b"%PDF-"):
            raise RuntimeError(f"Invalid PDF output for {tex_path.name}")
        shutil.copy2(built_pdf, pdf_path)


def build_all(papers_dir: Path, compile_pdf: bool = False) -> tuple[list[Path], list[Path]]:
    """Build ``papers/latex/*.tex`` (and optionally ``papers/pdf/*.pdf``) for all preprints."""
    latex_dir = papers_dir / "latex"
    pdf_dir = papers_dir / "pdf"
    latex_dir.mkdir(parents=True, exist_ok=True)
    tex_files: list[Path] = []
    pdf_files: list[Path] = []
    for md_path in sorted(papers_dir.glob("[0-9][0-9]-*.md")):
        tex_path = latex_dir / f"{md_path.stem}.tex"
        tex_src = convert_markdown_to_latex(md_path.read_text(encoding="utf-8"), stem=md_path.stem)
        tex_path.write_text(tex_src, encoding="utf-8")
        tex_files.append(tex_path)
        if compile_pdf:
            pdf_path = pdf_dir / f"{md_path.stem}.pdf"
            compile_tex_to_pdf(tex_path, pdf_path)
            pdf_files.append(pdf_path)
    return tex_files, pdf_files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build LaTeX and PDF preprints from Markdown.")
    parser.add_argument("--papers-dir", type=Path, default=DEFAULT_PAPERS_DIR)
    parser.add_argument("--compile-pdf", action="store_true", help="Also run xelatex twice per paper.")
    args = parser.parse_args(argv)
    tex_files, pdf_files = build_all(args.papers_dir, compile_pdf=args.compile_pdf)
    print(f"tex={len(tex_files)} pdf={len(pdf_files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
