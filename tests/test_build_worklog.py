from datetime import datetime, timezone
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_worklog as bw


SAMPLE_CONFIG = {
    "author": "mh0pe",
    "hf_author": "mh0pe",
    "window_months": 3,
    "tracked_repos": [
        "ScrollPrize/villa",
        "DomRusso2/reader-v5",
        "mh0pe/fast-ink-maps",
    ],
    "exclude_repos": [
        "Klipper3d/klipper",
        "sai2fast/zword",
        "mh0pe/vesuvius-worklog",
    ],
    "keywords": ["vesuvius-worklog", "vesuvius", "pherc"],
    "assets": [
        {
            "id": "mh0pe/fast-ink-maps",
            "kind": "github",
            "url": "https://github.com/mh0pe/fast-ink-maps",
            "license": "MIT",
            "summary": "Blackwell ink renderer.",
        },
        {
            "id": "mh0pe/vesuvius-b2-greek-letter-reader",
            "kind": "hf-model",
            "url": "https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader",
            "license": "CC BY-NC 4.0",
            "summary": "4-fold B2 Greek letter reader.",
        },
    ],
    "projects": {
        "ScrollPrize/villa": {
            "title": "ScrollPrize/villa",
            "role": "Upstream contribution",
            "summary": "Core Vesuvius toolkit.",
        },
        "mh0pe/fast-ink-maps": {
            "title": "mh0pe/fast-ink-maps",
            "role": "First-party repository",
            "summary": "B200/B300 ink maps.",
        },
        "huggingface/mh0pe": {
            "title": "Hugging Face (mh0pe)",
            "url": "https://huggingface.co/mh0pe",
            "role": "First-party models & datasets",
            "summary": "Public HF releases.",
        },
    },
    "manual_entries": [
        {
            "date": "2026-12-28",
            "project": "mh0pe/fast-ink-maps",
            "title": "Initial public release",
            "url": "https://github.com/mh0pe/fast-ink-maps",
            "kind": "release",
        },
        {
            "date": "2026-12-31",
            "project": "huggingface/mh0pe",
            "title": "Dataset release: vesuvius-atlas-30k-crosswalk",
            "url": "https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk",
            "kind": "release",
        },
    ],
}


class BuildWorklogTests(unittest.TestCase):
    def test_rolling_months_year_boundary(self):
        feb = datetime(2027, 2, 5, tzinfo=timezone.utc)
        self.assertEqual(bw.rolling_months(feb, 3), ["2027-02", "2027-01", "2026-12"])

    def test_filter_excludes_non_vesuvius_and_self_prs(self):
        items = [
            {"project": "ScrollPrize/villa", "title": "Fix chunk reads", "body": "", "kind": "pr"},
            {"project": "Klipper3d/klipper", "title": "vesuvius-worklog test", "body": "", "kind": "pr"},
            {"project": "mh0pe/vesuvius-worklog", "title": "Auto sync", "body": "", "kind": "pr"},
            {"project": "other/tool", "title": "Speed up crop", "body": "Part of vesuvius-worklog", "kind": "pr"},
            {"project": "other/unrelated", "title": "Fix typo", "body": "nothing here", "kind": "pr"},
        ]
        got = [i["project"] for i in bw.filter_items(items, SAMPLE_CONFIG)]
        self.assertEqual(got, ["ScrollPrize/villa", "other/tool"])

    def test_render_groups_by_month_and_project_with_empty_months_and_custom_url(self):
        now = datetime(2026, 12, 31, 18, 0, tzinfo=timezone.utc)
        items = [
            {
                "project": "ScrollPrize/villa",
                "number": 3250,
                "title": "Chunked intensity sampling",
                "body": "",
                "url": "https://github.com/ScrollPrize/villa/pull/3250",
                "state": "open",
                "date": "2026-12-31",
                "created_at": "2026-12-31",
                "kind": "pr",
            },
            {
                "project": "ScrollPrize/villa",
                "number": 100,
                "title": "Too old PR",
                "body": "",
                "url": "https://github.com/ScrollPrize/villa/pull/100",
                "state": "merged",
                "date": "2026-09-15",
                "created_at": "2026-09-15",
                "kind": "pr",
            },
        ]
        md = bw.render_worklog(items, SAMPLE_CONFIG, now=now)
        self.assertIn("## December 2026", md)
        self.assertIn("## November 2026", md)
        self.assertIn("## October 2026", md)
        self.assertIn("### [ScrollPrize/villa](https://github.com/ScrollPrize/villa) (Upstream contribution)", md)
        self.assertIn("### [Hugging Face (mh0pe)](https://huggingface.co/mh0pe) (First-party models & datasets)", md)
        self.assertNotIn("https://github.com/huggingface/mh0pe", md)
        self.assertIn("[#3250](https://github.com/ScrollPrize/villa/pull/3250)", md)
        self.assertIn("Initial public release", md)
        self.assertNotIn("Too old PR", md)
        self.assertEqual(md.count("_No public Vesuvius contributions recorded in this month._"), 2)
        self.assertLess(md.index("ScrollPrize/villa"), md.index("mh0pe/fast-ink-maps"))

    def test_fetch_public_assets_discovers_public_and_excludes_private(self):
        def fake_get(url, token=None):
            if "api.github.com" in url:
                return [
                    {"full_name": "mh0pe/fast-ink-maps", "private": False, "fork": False, "description": "dup"},
                    {"full_name": "mh0pe/Exp", "private": True, "fork": False, "description": "vesuvius private"},
                    {"full_name": "mh0pe/vesuvius-new-tool", "private": False, "fork": False, "description": "New Vesuvius helper", "html_url": "https://github.com/mh0pe/vesuvius-new-tool", "license": {"spdx_id": "MIT"}},
                    {"full_name": "mh0pe/unrelated", "private": False, "fork": False, "description": "Not related"},
                ]
            if "/models?" in url:
                return [
                    {"id": "mh0pe/vesuvius-b2-greek-letter-reader", "private": False},
                    {"id": "mh0pe/private-model", "private": True},
                    {"id": "mh0pe/new-public-model", "private": False, "cardData": {"license": "mit"}},
                ]
            if "/datasets?" in url:
                return [
                    {"id": "mh0pe/new-public-ds", "private": False, "cardData": {"license": "cc-by-nc-4.0"}},
                ]
            return []

        with patch.object(bw, "_http_get_json", side_effect=fake_get):
            assets = bw.fetch_public_assets(SAMPLE_CONFIG, token=None)

        ids = {a["id"] for a in assets}
        self.assertIn("mh0pe/fast-ink-maps", ids)
        self.assertIn("mh0pe/vesuvius-new-tool", ids)
        self.assertIn("mh0pe/new-public-model", ids)
        self.assertIn("mh0pe/new-public-ds", ids)
        self.assertNotIn("mh0pe/Exp", ids)
        self.assertNotIn("mh0pe/private-model", ids)
        self.assertNotIn("mh0pe/unrelated", ids)

        md = bw.render_catalog(assets)
        self.assertIn("### GitHub Repositories", md)
        self.assertIn("### Hugging Face Models & Datasets", md)
        self.assertIn("Blackwell ink renderer.", md)
        self.assertIn("https://huggingface.co/datasets/mh0pe/new-public-ds", md)

    def test_repo_aliases_deduplicates_renamed_repo_prs(self):
        cfg = {
            **SAMPLE_CONFIG,
            "tracked_repos": ["mh0pe/vesuvius-accelerators"],
            "repo_aliases": {"mh0pe/verda-offload": "mh0pe/vesuvius-accelerators"},
            "projects": {
                "mh0pe/vesuvius-accelerators": {
                    "title": "mh0pe/vesuvius-accelerators",
                    "role": "First-party repository",
                    "summary": "Shared core and portable CPU kernels.",
                }
            },
            "manual_entries": [],
        }

        def fake_get(url, token=None):
            if "/search/issues?" in url:
                return {
                    "items": [
                        {
                            "number": 3,
                            "title": "Add shared vesuvius_core",
                            "body": "",
                            "state": "closed",
                            "created_at": "2026-12-31T18:00:00Z",
                            "html_url": "https://github.com/mh0pe/verda-offload/pull/3",
                            "repository_url": "https://api.github.com/repos/mh0pe/verda-offload",
                            "pull_request": {"merged_at": "2026-12-31T20:16:00Z"},
                        }
                    ]
                }
            if "/repos/mh0pe/vesuvius-accelerators/pulls" in url:
                return [
                    {
                        "number": 3,
                        "title": "Add shared vesuvius_core",
                        "body": "",
                        "state": "closed",
                        "created_at": "2026-12-31T18:00:00Z",
                        "merged_at": "2026-12-31T20:16:00Z",
                        "html_url": "https://github.com/mh0pe/vesuvius-accelerators/pull/3",
                        "user": {"login": "mh0pe"},
                    }
                ]
            return []

        with patch.object(bw, "_http_get_json", side_effect=fake_get):
            prs = bw.fetch_prs(cfg, token=None)

        self.assertEqual(len(prs), 1)
        self.assertEqual(prs[0]["project"], "mh0pe/vesuvius-accelerators")
        self.assertEqual(prs[0]["url"], "https://github.com/mh0pe/vesuvius-accelerators/pull/3")

        md = bw.render_worklog(prs, cfg, now=datetime(2026, 12, 31, 21, 0, tzinfo=timezone.utc))
        self.assertIn("https://github.com/mh0pe/vesuvius-accelerators/pull/3", md)
        self.assertNotIn("mh0pe/verda-offload", md)

    def test_update_readme_is_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "README.md"
            p.write_text(
                "# Log\n\n<!-- CATALOG:START -->\noldcat\n<!-- CATALOG:END -->\n\n"
                "<!-- WORKLOG:START -->\nold\n<!-- WORKLOG:END -->\n",
                encoding="utf-8",
            )
            self.assertTrue(bw.update_readme(p, "new\n", catalog_body="newcat\n"))
            self.assertFalse(bw.update_readme(p, "new\n", catalog_body="newcat\n"))


if __name__ == "__main__":
    unittest.main()
