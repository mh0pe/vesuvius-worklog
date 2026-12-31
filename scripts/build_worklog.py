#!/usr/bin/env python3
"""Build the owned public asset catalog and rolling N-month changelog in README.md."""
from __future__ import annotations

import calendar
from collections import defaultdict
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request

CATALOG_START = "<!-- CATALOG:START -->"
CATALOG_END = "<!-- CATALOG:END -->"
START_MARKER = "<!-- WORKLOG:START -->"
END_MARKER = "<!-- WORKLOG:END -->"
API_ROOT = "https://api.github.com"
HF_API_ROOT = "https://huggingface.co/api"


def rolling_months(now: datetime, count: int) -> list[str]:
    """Return YYYY-MM keys newest-first ending at `now`'s UTC month."""
    year, month = now.year, now.month
    out: list[str] = []
    for _ in range(count):
        out.append(f"{year:04d}-{month:02d}")
        month -= 1
        if month == 0:
            month = 12
            year -= 1
    return out


def month_label(ym: str) -> str:
    year_s, month_s = ym.split("-")
    return f"{calendar.month_name[int(month_s)]} {year_s}"


def _repo_from_url(url: str) -> str:
    parts = url.rstrip("/").split("/")
    if "repos" in parts:
        idx = parts.index("repos")
        if idx + 2 < len(parts):
            return f"{parts[idx + 1]}/{parts[idx + 2]}"
    if "github.com" in parts:
        idx = parts.index("github.com")
        if idx + 2 < len(parts):
            return f"{parts[idx + 1]}/{parts[idx + 2]}"
    return ""


def _alias_map(config: dict) -> dict[str, str]:
    return {k.lower(): v for k, v in (config.get("repo_aliases") or {}).items()}


def _canonical_repo(repo: str, config: dict) -> str:
    return _alias_map(config).get((repo or "").lower(), repo)


def _canonical_url(url: str, config: dict) -> str:
    if not url:
        return url
    for old_l, new_repo in _alias_map(config).items():
        prefix = f"https://github.com/{old_l}"
        if url.lower() == prefix or url.lower().startswith(prefix + "/"):
            return f"https://github.com/{new_repo}{url[len(prefix):]}"
    return url


def _http_get_json(url: str, token: str | None = None) -> object:
    headers = {
        "Accept": "application/vnd.github+json" if "api.github.com" in url else "application/json",
        "User-Agent": "mh0pe-vesuvius-worklog",
    }
    if "api.github.com" in url:
        headers["X-GitHub-Api-Version"] = "2022-11-28"
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_public_assets(config: dict, token: str | None = None) -> list[dict]:
    """Merge curated `[[assets]]` with live public GitHub & Hugging Face discovery."""
    author = config["author"]
    hf_author = config.get("hf_author", author)
    tracked = {r.lower() for r in config.get("tracked_repos", [])}
    excluded = {r.lower() for r in config.get("exclude_repos", [])}
    keywords = [k.lower() for k in config.get("keywords", [])]

    by_key: dict[tuple[str, str], dict] = {}
    for asset in config.get("assets", []):
        key = (asset["kind"], asset["id"].lower())
        by_key[key] = dict(asset)

    # Auto-discover public non-fork GitHub repos owned by `author`.
    gh_url = f"{API_ROOT}/users/{urllib.parse.quote(author)}/repos?type=owner&per_page=100"
    try:
        repos = _http_get_json(gh_url, token)
    except urllib.error.HTTPError as exc:
        print(f"warning: GitHub repos API returned HTTP {exc.code}", file=sys.stderr)
        repos = []
    if isinstance(repos, list):
        for r in repos:
            if r.get("private") or r.get("fork"):
                continue
            full_name = _canonical_repo(r.get("full_name") or "", config)
            if not full_name or full_name.lower() in excluded:
                continue
            hay = f"{full_name}\n{r.get('description') or ''}".lower()
            if full_name.lower() not in tracked and full_name.lower() != f"{author.lower()}/vesuvius-worklog" and not any(kw in hay for kw in keywords):
                continue
            key = ("github", full_name.lower())
            if key not in by_key:
                lic = (r.get("license") or {}).get("spdx_id") or "—"
                if lic == "NOASSERTION":
                    lic = "See repo"
                by_key[key] = {
                    "id": full_name,
                    "kind": "github",
                    "url": _canonical_url(r.get("html_url") or f"https://github.com/{full_name}", config),
                    "license": lic,
                    "summary": (r.get("description") or "").strip() or "Public Vesuvius repository.",
                }

    # Auto-discover public Hugging Face models, datasets, and Spaces (unauthenticated).
    for api_kind, cat_kind, url_prefix in (
        ("models", "hf-model", "https://huggingface.co/"),
        ("datasets", "hf-dataset", "https://huggingface.co/datasets/"),
        ("spaces", "hf-space", "https://huggingface.co/spaces/"),
    ):
        hf_url = f"{HF_API_ROOT}/{api_kind}?author={urllib.parse.quote(hf_author)}&limit=100"
        try:
            items = _http_get_json(hf_url, None)
        except urllib.error.HTTPError as exc:
            print(f"warning: Hugging Face {api_kind} API returned HTTP {exc.code}", file=sys.stderr)
            continue
        except urllib.error.URLError as exc:
            print(f"warning: Hugging Face {api_kind} API unreachable: {exc}", file=sys.stderr)
            continue
        if not isinstance(items, list):
            continue
        for item in items:
            if item.get("private"):
                continue
            hf_id = item.get("id") or ""
            if not hf_id:
                continue
            key = (cat_kind, hf_id.lower())
            if key not in by_key:
                card = item.get("cardData") or {}
                lic = str(card.get("license") or "See card")
                by_key[key] = {
                    "id": hf_id,
                    "kind": cat_kind,
                    "url": f"{url_prefix}{hf_id}",
                    "license": lic,
                    "summary": f"Public Hugging Face {api_kind[:-1]}.",
                }

    return list(by_key.values())


def render_catalog(assets: list[dict]) -> str:
    """Render owned GitHub repositories and Hugging Face assets tables."""
    gh = [a for a in assets if a.get("kind") == "github"]
    hf = [a for a in assets if str(a.get("kind", "")).startswith("hf-")]
    kind_labels = {
        "hf-model": "Model",
        "hf-dataset": "Dataset",
        "hf-space": "Space",
    }

    lines: list[str] = []
    if gh:
        lines.append("### GitHub Repositories")
        lines.append("")
        lines.append("| Repository | License | Summary |")
        lines.append("|---|---|---|")
        for a in sorted(gh, key=lambda x: x["id"].lower()):
            lines.append(f"| [{a['id']}]({a['url']}) | {a.get('license', '—')} | {a.get('summary', '')} |")
        lines.append("")

    if hf:
        lines.append("### Hugging Face Models & Datasets")
        lines.append("")
        lines.append("| Asset | Kind | License | Summary |")
        lines.append("|---|---|---|---|")
        for a in sorted(hf, key=lambda x: (x["kind"], x["id"].lower())):
            lbl = kind_labels.get(a["kind"], a["kind"])
            lines.append(f"| [{a['id']}]({a['url']}) | {lbl} | {a.get('license', '—')} | {a.get('summary', '')} |")
        lines.append("")

    if not lines:
        lines.append("_No public assets indexed yet._")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def fetch_prs(config: dict, token: str | None) -> list[dict]:
    """Fetch PRs via both Search API and per-repo pulls API to avoid search lag."""
    author = config["author"]
    author_l = author.lower()
    seen: dict[str, dict] = {}

    page = 1
    while page <= 5:
        q = urllib.parse.quote(f"is:pr author:{author} is:public")
        url = f"{API_ROOT}/search/issues?q={q}&sort=created&order=desc&per_page=100&page={page}"
        try:
            payload = _http_get_json(url, token)
        except urllib.error.HTTPError as exc:
            print(f"warning: search API page {page} returned HTTP {exc.code}", file=sys.stderr)
            break
        items = payload.get("items", []) if isinstance(payload, dict) else []
        for item in items:
            pr_url = _canonical_url(item.get("html_url", ""), config)
            repo = _canonical_repo(_repo_from_url(item.get("repository_url") or pr_url), config)
            pr_num = item.get("number")
            pr_info = item.get("pull_request") or {}
            if item.get("state") == "closed" and pr_info.get("merged_at"):
                state = "merged"
                event_date = pr_info["merged_at"][:10]
            else:
                state = item.get("state", "open")
                event_date = (item.get("created_at") or "")[:10]
            dedup_key = f"{repo.lower()}#{pr_num}" if pr_num is not None else pr_url
            if dedup_key:
                seen[dedup_key] = {
                    "project": repo,
                    "number": pr_num,
                    "title": (item.get("title") or "").strip(),
                    "body": item.get("body") or "",
                    "url": pr_url,
                    "state": state,
                    "date": event_date,
                    "created_at": (item.get("created_at") or "")[:10],
                    "kind": "pr",
                }
        if len(items) < 100:
            break
        page += 1

    for repo in config.get("tracked_repos", []):
        canon_repo = _canonical_repo(repo, config)
        url = f"{API_ROOT}/repos/{repo}/pulls?state=all&sort=created&direction=desc&per_page=30"
        try:
            pulls = _http_get_json(url, token)
        except urllib.error.HTTPError as exc:
            print(f"warning: pulls API for {repo} returned HTTP {exc.code}", file=sys.stderr)
            continue
        if not isinstance(pulls, list):
            continue
        for pr in pulls:
            user = pr.get("user") or {}
            if (user.get("login") or "").lower() != author_l:
                continue
            pr_url = _canonical_url(pr.get("html_url", ""), config)
            pr_num = pr.get("number")
            if pr.get("merged_at"):
                state = "merged"
                event_date = pr["merged_at"][:10]
            else:
                state = pr.get("state", "open")
                event_date = (pr.get("created_at") or "")[:10]
            dedup_key = f"{canon_repo.lower()}#{pr_num}" if pr_num is not None else pr_url
            if dedup_key:
                seen[dedup_key] = {
                    "project": canon_repo,
                    "number": pr_num,
                    "title": (pr.get("title") or "").strip(),
                    "body": pr.get("body") or "",
                    "url": pr_url,
                    "state": state,
                    "date": event_date,
                    "created_at": (pr.get("created_at") or "")[:10],
                    "kind": "pr",
                }

    return list(seen.values())


def filter_items(items: list[dict], config: dict) -> list[dict]:
    """Keep Vesuvius PRs/releases and drop excluded repositories."""
    tracked = {_canonical_repo(r, config).lower() for r in config.get("tracked_repos", [])}
    excluded = {r.lower() for r in config.get("exclude_repos", [])}
    keywords = [k.lower() for k in config.get("keywords", [])]

    kept: list[dict] = []
    for item in items:
        repo = _canonical_repo(item.get("project") or "", config).lower()
        if repo in excluded:
            continue
        if item.get("kind") == "release" or repo in tracked:
            kept.append(item)
            continue
        haystack = f"{item.get('title', '')}\n{item.get('body', '')}".lower()
        if any(kw in haystack for kw in keywords):
            kept.append(item)
    return kept


def render_worklog(items: list[dict], config: dict, *, now: datetime | None = None) -> str:
    """Render the rolling N-month Markdown changelog grouped by project."""
    now = now or datetime.now(timezone.utc)
    count = int(config.get("window_months", 3))
    months = rolling_months(now, count)
    projects_meta = config.get("projects", {})

    all_items = []
    for item in items:
        norm = dict(item)
        norm["project"] = _canonical_repo(norm.get("project") or "", config)
        norm["url"] = _canonical_url(norm.get("url") or "", config)
        all_items.append(norm)
    for entry in config.get("manual_entries", []):
        all_items.append({
            "project": _canonical_repo(entry["project"], config),
            "number": None,
            "title": entry["title"],
            "body": "",
            "url": _canonical_url(entry["url"], config),
            "state": entry.get("kind", "release"),
            "date": entry["date"],
            "created_at": entry["date"],
            "kind": entry.get("kind", "release"),
        })

    filtered = filter_items(all_items, config)
    by_month: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for item in filtered:
        ym = (item.get("date") or item.get("created_at") or "")[:7]
        if ym in months:
            by_month[ym][item["project"]].append(item)

    def _project_sort_key(repo: str) -> tuple[int, str]:
        meta = projects_meta.get(repo, {})
        role = (meta.get("role") or "").lower()
        is_upstream = 0 if "upstream" in role else 1
        return (is_upstream, repo.lower())

    lines: list[str] = [
        f"_Last synced: {now.strftime('%Y-%m-%d %H:%M UTC')} · Rolling window: "
        f"{month_label(months[-1])} – {month_label(months[0])}_",
        "",
    ]

    for ym in months:
        month_projects = by_month.get(ym, {})
        total_items = sum(len(v) for v in month_projects.values())
        lines.append(f"## {month_label(ym)}")
        lines.append("")
        if total_items == 0:
            lines.append("_No public Vesuvius contributions recorded in this month._")
            lines.append("")
            continue

        for repo in sorted(month_projects.keys(), key=_project_sort_key):
            meta = projects_meta.get(repo, {})
            title = meta.get("title", repo)
            proj_url = meta.get("url") or f"https://github.com/{repo}"
            role = meta.get("role", "")
            suffix = f" ({role})" if role else ""
            lines.append(f"### [{title}]({proj_url}){suffix}")
            if meta.get("summary"):
                lines.append(f"_{meta['summary']}_")
            lines.append("")
            entries = sorted(
                month_projects[repo],
                key=lambda x: (x.get("date", ""), x.get("number") or 0),
                reverse=True,
            )
            for e in entries:
                if e.get("kind") == "pr" and e.get("number") is not None:
                    lines.append(
                        f"- `{e['date']}` **[{e['state']}]** "
                        f"[#{e['number']}]({e['url']}) — {e['title']}"
                    )
                else:
                    lines.append(
                        f"- `{e['date']}` **[{e['state']}]** [{e['title']}]({e['url']})"
                    )
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _replace_section(text: str, start: str, end: str, body: str, label: str) -> str:
    if start not in text or end not in text:
        raise ValueError(f"Missing {start} / {end} markers in {label}")
    prefix, rest = text.split(start, 1)
    _, suffix = rest.split(end, 1)
    return f"{prefix}{start}\n{body}{end}{suffix}"


def update_readme(readme_path: Path, body: str, catalog_body: str | None = None) -> bool:
    """Replace marker sections in README.md. Returns True if changed."""
    current = readme_path.read_text(encoding="utf-8")
    updated = _replace_section(current, START_MARKER, END_MARKER, body, str(readme_path))
    if catalog_body is not None:
        updated = _replace_section(updated, CATALOG_START, CATALOG_END, catalog_body, str(readme_path))
    if updated == current:
        return False
    readme_path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    config = tomllib.loads((root / "worklog.toml").read_text(encoding="utf-8"))
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    assets = fetch_public_assets(config, token)
    catalog_md = render_catalog(assets)
    prs = fetch_prs(config, token)
    rendered = render_worklog(prs, config)
    changed = update_readme(root / "README.md", rendered, catalog_body=catalog_md)
    print(f"assets={len(assets)} fetched={len(prs)} changed={changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
