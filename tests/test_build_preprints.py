"""Unit tests for scripts/build_preprints.py (offline, deterministic)."""

from __future__ import annotations

import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

from scripts import build_preprints as bp


SAMPLE_MD = """# Test Title with Greek Β and Δ

*Research preprint · 1 January 2027 · Not peer reviewed*

*Formats: **Markdown** · [LaTeX](latex/99-test.tex) · [PDF](pdf/99-test.pdf)*

> **Public Preprint Scope Note:** Synthetic scope note with `code_id` and 100%.

## Abstract

First paragraph with 50% gain and 10² µm² area.

**Keywords** · test, synthetic, latex

## 1. Introduction

Plain text with **bold**, *italic*, `a/b_c`, [rel](06-other.md), [parent](../data/x.csv), [ext](https://example.org/p#a), and https://example.org/bare.

### 1.1 Subsection

#### Detail

---

| Name | Score | Ratio |
|---|---:|:---:|
| alpha | 10 | 1.5 |
| beta | 20 | 2.0 |

- bullet one
- bullet two

1. first ref https://example.org/one
2. second ref

```python
print("hi")
```

## References

1. Author (2026). Title. https://example.org/ref1
"""


class BuildPreprintsTests(unittest.TestCase):
    def test_escape_and_resolve_helpers(self) -> None:
        self.assertEqual(bp.escape_latex("a_b & c% $1 #2 {3} ^ ~ \\ ²³⁶⁷⁸⁻₂"),
                         r"a\_b \& c\% \$1 \#2 \{3\} \textasciicircum{} \textasciitilde{} \textbackslash{} "
                         r"\textsuperscript{2}\textsuperscript{3}\textsuperscript{6}"
                         r"\textsuperscript{7}\textsuperscript{8}\textsuperscript{-}\textsubscript{2}")
        self.assertEqual(bp.escape_url("https://a.b/x_y#z%20\\"), r"https://a.b/x\_y\#z\%20\%5C")
        self.assertEqual(bp.resolve_url("https://example.org"), "https://example.org")
        self.assertEqual(bp.resolve_url("../data/a.csv"), f"{bp.GITHUB_BLOB_BASE}/data/a.csv")
        self.assertEqual(bp.resolve_url("06-x.md"), f"{bp.GITHUB_BLOB_BASE}/papers/06-x.md")
        self.assertIn(r"\allowbreak{}", bp.escape_code("a/b_c"))

    def test_table_parsing_and_render(self) -> None:
        self.assertFalse(bp.is_table_separator("no pipes"))
        self.assertTrue(bp.is_table_separator("|---|:---:|---:|"))
        self.assertEqual(bp.parse_alignments("|---|:---:|---:|"), ["l", "c", "r"])
        wide_hdr = [f"C{i}" for i in range(9)]
        wide_align = "|" + "|".join(["---"] * 9) + "|"
        wide_rows = [[f"val{i}" for i in range(7)]]  # exercise padding
        tex = bp.render_table(wide_hdr, wide_align, wide_rows)
        self.assertIn(r"\fontsize{6.8}{8.4}\selectfont", tex)
        self.assertIn(r"\begin{longtable}", tex)
        self.assertIn(r"\bottomrule", tex)
        tex7 = bp.render_table(wide_hdr[:7], "|" + "|".join(["---"] * 7) + "|", [wide_rows[0][:7]])
        self.assertIn(r"\scriptsize", tex7)

    def test_convert_markdown_to_latex_full_features(self) -> None:
        tex = bp.convert_markdown_to_latex(SAMPLE_MD, stem="99-test")
        self.assertIn(r"\documentclass[11pt,a4paper]{article}", tex)
        self.assertNotIn("*Formats:", tex)
        self.assertIn(r"\fcolorbox{noteborder}{notebg}", tex)
        self.assertIn(r"\begin{abstract}\noindent", tex)
        self.assertIn(r"\end{abstract}", tex)
        self.assertIn(r"\section*{1. Introduction}", tex)
        self.assertIn(r"\subsection*{1.1 Subsection}", tex)
        self.assertIn(r"\subsubsection*{Detail}", tex)
        self.assertIn(r"\begin{longtable}", tex)
        self.assertIn(r"\begin{itemize}", tex)
        self.assertIn(r"\begin{enumerate}", tex)
        self.assertIn(r"\begin{verbatim}", tex)
        self.assertIn(r"\href{https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/06-other.md}{rel}", tex)
        self.assertIn(r"\href{https://github.com/mh0pe/vesuvius-worklog/blob/main/data/x.csv}{parent}", tex)
        self.assertIn(r"\url{https://example.org/bare}.", tex)
        self.assertTrue(tex.rstrip().endswith(r"\end{document}"))

    def test_convert_unclosed_abstract_and_fence(self) -> None:
        md = "# Only Title\n\n## Abstract\n\nShort abstract without keywords.\n\n```text\nhello\n"
        tex = bp.convert_markdown_to_latex(md, stem="short")
        self.assertIn(r"\end{abstract}", tex)
        self.assertIn(r"\end{verbatim}", tex)

    def test_compile_tex_to_pdf_paths_and_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            tex = td / "a.tex"
            pdf = td / "out" / "a.pdf"
            tex.write_text(r"\documentclass{article}\begin{document}Hi\end{document}", encoding="utf-8")

            with mock.patch("scripts.build_preprints.shutil.which", return_value=None):
                with self.assertRaisesRegex(RuntimeError, "xelatex not found"):
                    bp.compile_tex_to_pdf(tex, pdf)

            def fake_ok(cmd, cwd, env, stdout, stderr, text, check):
                (Path(cwd) / "a.pdf").write_bytes(b"%PDF-1.5\nfake")
                (Path(cwd) / "a.log").write_text("Output written on a.pdf (1 page).\n", encoding="utf-8")
                return subprocess.CompletedProcess(cmd, 0, "ok")

            with mock.patch("scripts.build_preprints.shutil.which", return_value="/usr/bin/xelatex"), \
                 mock.patch("scripts.build_preprints.subprocess.run", side_effect=fake_ok):
                bp.compile_tex_to_pdf(tex, pdf)
            self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))

            def fake_fail(cmd, cwd, env, stdout, stderr, text, check):
                return subprocess.CompletedProcess(cmd, 1, "! LaTeX Error")

            with mock.patch("scripts.build_preprints.shutil.which", return_value="/usr/bin/xelatex"), \
                 mock.patch("scripts.build_preprints.subprocess.run", side_effect=fake_fail):
                with self.assertRaisesRegex(RuntimeError, "xelatex failed"):
                    bp.compile_tex_to_pdf(tex, pdf)

            def fake_missing_glyph(cmd, cwd, env, stdout, stderr, text, check):
                (Path(cwd) / "a.pdf").write_bytes(b"%PDF-1.5\nfake")
                (Path(cwd) / "a.log").write_text("Missing character: There is no X in font\n", encoding="utf-8")
                return subprocess.CompletedProcess(cmd, 0, "ok")

            with mock.patch("scripts.build_preprints.shutil.which", return_value="/usr/bin/xelatex"), \
                 mock.patch("scripts.build_preprints.subprocess.run", side_effect=fake_missing_glyph):
                with self.assertRaisesRegex(RuntimeError, "Missing glyphs"):
                    bp.compile_tex_to_pdf(tex, pdf)

            def fake_bad_pdf(cmd, cwd, env, stdout, stderr, text, check):
                (Path(cwd) / "a.pdf").write_bytes(b"NOTPDF")
                (Path(cwd) / "a.log").write_text("ok\n", encoding="utf-8")
                return subprocess.CompletedProcess(cmd, 0, "ok")

            with mock.patch("scripts.build_preprints.shutil.which", return_value="/usr/bin/xelatex"), \
                 mock.patch("scripts.build_preprints.subprocess.run", side_effect=fake_bad_pdf):
                with self.assertRaisesRegex(RuntimeError, "Invalid PDF"):
                    bp.compile_tex_to_pdf(tex, pdf)

    def test_build_all_and_main_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdir = Path(tmp)
            (pdir / "01-demo.md").write_text(SAMPLE_MD, encoding="utf-8")
            (pdir / "README.md").write_text("# Ignore\n", encoding="utf-8")
            with mock.patch("scripts.build_preprints.compile_tex_to_pdf") as mock_compile:
                buf = io.StringIO()
                with mock.patch("sys.stdout", buf):
                    rc = bp.main(["--papers-dir", str(pdir), "--compile-pdf"])
            self.assertEqual(rc, 0)
            self.assertEqual(buf.getvalue().strip(), "tex=1 pdf=1")
            self.assertTrue((pdir / "latex" / "01-demo.tex").is_file())
            mock_compile.assert_called_once()


if __name__ == "__main__":
    unittest.main()
