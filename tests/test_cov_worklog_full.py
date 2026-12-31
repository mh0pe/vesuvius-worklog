from __future__ import annotations

import csv
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
import urllib.error
from unittest.mock import MagicMock, patch

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_worklog as bw

try:
    from PIL import Image
    import build_charts as bc

    HAS_CHARTS = Path(bc.FONT_REG).exists() and Path(bc.FONT_BOLD).exists()
except Exception:
    Image = None
    bc = None
    HAS_CHARTS = False

try:
    import cv2  # noqa: F401
    import numpy as np
    import vc_delta3d  # noqa: F401
    import zarr
    import bench_real_scrolls as brs

    HAS_BENCH = True
except Exception:
    np = None
    zarr = None
    brs = None
    HAS_BENCH = False


class BuildWorklogFullCoverageTests(unittest.TestCase):
    def test_url_and_alias_helpers(self):
        self.assertEqual(bw._repo_from_url("https://api.github.com/repos/ScrollPrize/villa"), "ScrollPrize/villa")
        self.assertEqual(bw._repo_from_url("https://github.com/DomRusso2/reader-v5/pull/4"), "DomRusso2/reader-v5")
        self.assertEqual(bw._repo_from_url("https://github.com/only-owner"), "")
        self.assertEqual(bw._repo_from_url("https://api.github.com/repos/only-owner"), "")
        self.assertEqual(bw._repo_from_url("https://example.com/unrelated/path"), "")

        cfg = {"repo_aliases": {"mh0pe/verda-offload": "mh0pe/vesuvius-accelerators"}}
        self.assertEqual(bw._canonical_url("", cfg), "")
        self.assertEqual(
            bw._canonical_url("https://github.com/mh0pe/verda-offload", cfg),
            "https://github.com/mh0pe/vesuvius-accelerators",
        )
        self.assertEqual(
            bw._canonical_url("https://huggingface.co/mh0pe/model", cfg),
            "https://huggingface.co/mh0pe/model",
        )

    def test_http_get_json_headers_and_parsing(self):
        captured = []

        def fake_urlopen(req, timeout=30):
            captured.append((req.full_url, dict(req.header_items()), timeout))
            cm = MagicMock()
            cm.__enter__.return_value.read.return_value = b'{"status": "ok"}'
            return cm

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            gh_res = bw._http_get_json("https://api.github.com/users/mh0pe/repos", token="tok123")
            hf_res = bw._http_get_json("https://huggingface.co/api/models?author=mh0pe", token="tok123")

        self.assertEqual(gh_res, {"status": "ok"})
        self.assertEqual(hf_res, {"status": "ok"})
        gh_headers = {k.lower(): v for k, v in captured[0][1].items()}
        hf_headers = {k.lower(): v for k, v in captured[1][1].items()}
        self.assertEqual(gh_headers["authorization"], "Bearer tok123")
        self.assertEqual(gh_headers["x-github-api-version"], "2022-11-28")
        self.assertNotIn("authorization", hf_headers)

    def test_fetch_public_assets_error_and_edge_branches(self):
        cfg = {
            "author": "mh0pe",
            "hf_author": "mh0pe",
            "tracked_repos": ["mh0pe/vesuvius-accelerators"],
            "exclude_repos": ["mh0pe/excluded-repo"],
            "keywords": ["vesuvius"],
            "assets": [],
        }

        def fake_get_errors(url, token=None):
            if "api.github.com" in url:
                raise urllib.error.HTTPError(url, 502, "Bad Gateway", None, None)
            if "/models?" in url:
                raise urllib.error.HTTPError(url, 429, "Rate limit", None, None)
            if "/datasets?" in url:
                raise urllib.error.URLError("offline")
            return {"unexpected": "dict"}

        with patch.object(bw, "_http_get_json", side_effect=fake_get_errors), patch("sys.stderr", new=io.StringIO()):
            assets = bw.fetch_public_assets(cfg, token=None)
        self.assertEqual(assets, [])
        self.assertEqual(bw.render_catalog(assets), "_No public assets indexed yet._\n")

        def fake_get_edges(url, token=None):
            if "api.github.com" in url:
                return [
                    {"full_name": "", "private": False, "fork": False},
                    {"full_name": "mh0pe/excluded-repo", "private": False, "fork": False, "description": "vesuvius"},
                    {
                        "full_name": "mh0pe/vesuvius-custom",
                        "private": False,
                        "fork": False,
                        "description": "",
                        "license": {"spdx_id": "NOASSERTION"},
                    },
                ]
            if "/spaces?" in url:
                return [
                    {"id": "", "private": False},
                    {"id": "mh0pe/vesuvius-space", "private": False, "cardData": None},
                ]
            return []

        with patch.object(bw, "_http_get_json", side_effect=fake_get_edges):
            assets2 = bw.fetch_public_assets(cfg, token=None)

        by_id = {a["id"]: a for a in assets2}
        self.assertEqual(by_id["mh0pe/vesuvius-custom"]["license"], "See repo")
        self.assertEqual(by_id["mh0pe/vesuvius-custom"]["summary"], "Public Vesuvius repository.")
        self.assertEqual(by_id["mh0pe/vesuvius-space"]["kind"], "hf-space")
        md = bw.render_catalog(assets2)
        self.assertIn("| [mh0pe/vesuvius-space](https://huggingface.co/spaces/mh0pe/vesuvius-space) | Space |", md)

    def test_fetch_prs_pagination_errors_and_open_states(self):
        cfg = {
            "author": "mh0pe",
            "tracked_repos": ["ScrollPrize/villa", "DomRusso2/reader-v5", "pytorch/xla"],
        }

        page1_items = [
            {
                "number": i + 1,
                "title": f"Open PR {i + 1}",
                "body": "vesuvius",
                "state": "open",
                "created_at": "2026-12-31T10:00:00Z",
                "html_url": f"https://github.com/ScrollPrize/villa/pull/{i + 1}",
                "repository_url": "https://api.github.com/repos/ScrollPrize/villa",
                "pull_request": {"merged_at": None},
            }
            for i in range(100)
        ]

        def fake_get(url, token=None):
            if "/search/issues?" in url:
                if "page=1" in url:
                    return {"items": page1_items}
                raise urllib.error.HTTPError(url, 403, "Search rate limit", None, None)
            if "/repos/ScrollPrize/villa/pulls" in url:
                raise urllib.error.HTTPError(url, 500, "Server error", None, None)
            if "/repos/DomRusso2/reader-v5/pulls" in url:
                return {"message": "not a list"}
            if "/repos/pytorch/xla/pulls" in url:
                return [
                    {
                        "number": 10,
                        "title": "Someone else PR",
                        "body": "",
                        "state": "open",
                        "created_at": "2026-12-31T11:00:00Z",
                        "merged_at": None,
                        "html_url": "https://github.com/pytorch/xla/pull/10",
                        "user": {"login": "other-author"},
                    },
                    {
                        "number": 9779,
                        "title": "Propagate mat_mul_precision()",
                        "body": "",
                        "state": "open",
                        "created_at": "2026-12-31T12:00:00Z",
                        "merged_at": None,
                        "html_url": "https://github.com/pytorch/xla/pull/9779",
                        "user": {"login": "mh0pe"},
                    },
                ]
            return []

        with patch.object(bw, "_http_get_json", side_effect=fake_get), patch("sys.stderr", new=io.StringIO()):
            prs = bw.fetch_prs(cfg, token=None)

        self.assertEqual(len(prs), 101)
        xla_prs = [p for p in prs if p["project"] == "pytorch/xla"]
        self.assertEqual(len(xla_prs), 1)
        self.assertEqual(xla_prs[0]["state"], "open")

    def test_update_readme_missing_markers_and_main_entrypoint(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bad_readme = root / "BAD.md"
            bad_readme.write_text("# Missing markers\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                bw.update_readme(bad_readme, "body\n")

            (root / "scripts").mkdir()
            (root / "worklog.toml").write_text(
                'author = "mh0pe"\nwindow_months = 2\ntracked_repos = ["ScrollPrize/villa"]\n',
                encoding="utf-8",
            )
            readme = root / "README.md"
            readme.write_text(
                "# Title\n\n<!-- CATALOG:START -->\nold\n<!-- CATALOG:END -->\n\n"
                "<!-- WORKLOG:START -->\nold\n<!-- WORKLOG:END -->\n",
                encoding="utf-8",
            )
            fake_script = root / "scripts" / "build_worklog.py"
            with (
                patch.object(bw, "__file__", str(fake_script)),
                patch.object(bw, "_http_get_json", return_value=[]),
                patch.dict(os.environ, {"GITHUB_TOKEN": ""}, clear=False),
                patch("sys.stdout", new=io.StringIO()) as out,
            ):
                rc = bw.main()
            self.assertEqual(rc, 0)
            self.assertIn("changed=True", out.getvalue())
            updated_text = readme.read_text(encoding="utf-8")
            self.assertIn("_No public assets indexed yet._", updated_text)


@unittest.skipUnless(HAS_CHARTS, "Pillow and DejaVu fonts required")
class BuildChartsCoverageTests(unittest.TestCase):
    def test_build_all_charts_into_temp_dir(self):
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td) / "charts"
            with patch.object(bc, "CHART_DIR", out_dir), patch("sys.stdout", new=io.StringIO()) as out:
                bc.main()

            for name in (
                "reader-v5-uint8-normalise.png",
                "villa-intensity-sampling.png",
                "pytorch-xla-conv-precision.png",
            ):
                p = out_dir / name
                self.assertTrue(p.exists(), f"Missing rendered chart {name}")
                with Image.open(p) as im:
                    self.assertEqual(im.size, (1280, 560))
            self.assertIn("wrote", out.getvalue())


@unittest.skipUnless(HAS_BENCH, "numpy, scipy, opencv, zarr, and vc_delta3d required")
class BenchRealScrollsCoverageTests(unittest.TestCase):
    def test_open_s3_zarr_and_fetch_or_load_crop_caching(self):
        class FakeRemoteArray:
            shape = (40, 40, 40)
            chunks = (16, 16, 16)
            dtype = np.dtype("uint8")

            def __getitem__(self, key):
                zs, ys, xs = key
                zz, yy, xx = np.ogrid[zs, ys, xs]
                return ((zz + yy + xx) % 200 + 1).astype(np.uint8)

        with tempfile.TemporaryDirectory() as td:
            cache_dir = Path(td) / "cache"
            with patch.object(brs.zarr, "open_array", return_value=FakeRemoteArray()) as mock_open:
                arr = brs.open_s3_zarr("PHerc0814.zarr")
                self.assertEqual(arr.shape, (40, 40, 40))
                mock_open.assert_called_once_with(
                    "https://vesuvius-challenge-open-data.s3.amazonaws.com/PHerc0814.zarr/0",
                    mode="r",
                )

                with patch.object(brs, "CACHE_DIR", cache_dir), patch("sys.stdout", new=io.StringIO()):
                    c1 = brs.fetch_or_load_crop("PHercTest", "PHercTest.zarr", 100, 100, 100, 16)
                    self.assertEqual(c1.shape, (16, 16, 16))
                    self.assertTrue((cache_dir / "PHercTest_16.npy").exists())
                    c2 = brs.fetch_or_load_crop("PHercTest", "PHercTest.zarr", 0, 0, 0, 16)
                    self.assertTrue(np.array_equal(c1, c2))

    def test_lut_normalisation_and_stats_edge_cases(self):
        rng = np.random.RandomState(42)
        # > 65,536 voxels to exercise multi-chunk L2 loop in normalise_l2_lut
        patch_u8 = rng.randint(0, 256, size=(8, 96, 96), dtype=np.uint8)
        ref = brs.normalise_orig(patch_u8)
        got_l2 = brs.normalise_l2_lut(patch_u8)
        got_cv2 = brs.normalise_cv2_lut(patch_u8)
        self.assertTrue(np.array_equal(ref, got_l2))
        self.assertTrue(np.array_equal(ref, got_cv2))

        # Float32 non-uint8 fallback path
        patch_f32 = patch_u8[:2, :16, :16].astype(np.float32)
        self.assertTrue(np.array_equal(brs.normalise_l2_lut(patch_f32), brs.normalise_orig(patch_f32)))
        self.assertTrue(np.array_equal(brs.normalise_cv2_lut(patch_f32), brs.normalise_orig(patch_f32)))

        # Unmasked constant nonzero patch (scale <= 1e-6 fallback)
        const_u8 = np.full((4, 8, 8), 77, dtype=np.uint8)
        self.assertTrue(np.array_equal(brs.normalise_orig(const_u8), brs.normalise_l2_lut(const_u8)))

        # Masked constant nonzero patch (nz >= 64, mad == 0 -> weighted std fallback)
        const_big = np.full((4, 24, 24), 120, dtype=np.uint8)
        self.assertTrue(np.array_equal(brs.normalise_orig(const_big), brs.normalise_l2_lut(const_big)))

        # Empty uint8 patch (total == 0 -> ok=False zero return)
        empty_u8 = np.zeros((0,), dtype=np.uint8)
        lut, ok = brs.build_uint8_lut(empty_u8)
        self.assertFalse(ok)
        self.assertEqual(lut.shape, (256,))
        self.assertEqual(brs.normalise_l2_lut(empty_u8).size, 0)
        self.assertEqual(brs.normalise_cv2_lut(empty_u8).size, 0)

        # Exact integer percentile index (lo == hi) and single-element stats
        cdf = np.array([0, 5, 10], dtype=np.int64)
        self.assertEqual(float(brs._pct_from_cdf(cdf, 10, 0.0)), 1.0)
        st1_o = brs.compute_stats_orig([42.0])
        st1_f = brs.compute_stats_fast_u8([42.0])
        self.assertEqual(st1_o["median"], st1_f["median"])

        # Real Zarr v3 group test + multi-batch (>1000 samples) chunked vs stock parity
        with tempfile.TemporaryDirectory() as td:
            grp = zarr.open_group(str(Path(td) / "t.zarr"), mode="w")
            za = grp.create_array("v", shape=(24, 24, 24), chunks=(8, 8, 8), dtype=np.uint8, overwrite=True)
            arr_data = rng.randint(0, 256, size=(24, 24, 24), dtype=np.uint8)
            za[:] = arr_data
            c_real_o = brs.CountingZarr(za)
            c_real_f = brs.CountingZarr(za)
            self.assertEqual(
                brs.stock_sample_zarr_3d(c_real_o, 40, seed=99),
                brs.chunked_sample_zarr_3d(c_real_f, 40, seed=99),
            )
            self.assertLess(c_real_f.reads, c_real_o.reads)

        class FastChunkedArray:
            def __init__(self, data, chunks=(8, 8, 8)):
                self._data = data
                self.shape = data.shape
                self.chunks = chunks
                self.dtype = data.dtype

            def __getitem__(self, key):
                return self._data[key]

        fast_arr = FastChunkedArray(arr_data)
        c_orig = brs.CountingZarr(fast_arr)
        c_fast = brs.CountingZarr(fast_arr)
        vo = brs.stock_sample_zarr_3d(c_orig, 1200, seed=99)
        vf = brs.chunked_sample_zarr_3d(c_fast, 1200, seed=99)
        self.assertEqual(vo, vf)
        self.assertLess(c_fast.reads, c_orig.reads)

    def test_main_end_to_end_offline_with_fallbacks(self):
        class FastLocalZarrArray:
            def __init__(self, shape, chunks, dtype):
                self._buf = np.zeros(shape, dtype=dtype)
                self.shape = shape
                self.chunks = chunks
                self.dtype = np.dtype(dtype)

            def __setitem__(self, key, val):
                self._buf[key] = val

            def __getitem__(self, key):
                return self._buf[key]

        class FastLocalZarrGroup:
            def create_array(self, name, *, shape, chunks, dtype, overwrite=True):
                return FastLocalZarrArray(shape, chunks, dtype)

        class SyntheticS3Volume:
            shape = (2400, 2400, 2400)
            chunks = (64, 64, 64)
            dtype = np.dtype("uint8")

            def __getitem__(self, key):
                if all(isinstance(k, int) for k in key):
                    z, y, x = key
                    return np.uint8(((z * 7 + y * 13 + x * 17) % 250) + 1)
                zs, ys, xs = key
                zz, yy, xx = np.ogrid[zs, ys, xs]
                return (((zz * 7 + yy * 13 + xx * 17) % 250) + 1).astype(np.uint8)

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            out_dir = tmp / "out"
            cache_dir = tmp / "cache"
            pairs_path = tmp / "pairs.json"
            pairs_path.write_text(
                json.dumps(
                    {
                        "PHerc0814": {"new": "s814_new", "old": "s814_old"},
                        "PHerc1203": {"new": "s1203_fail_primary", "old": "s1203_old"},
                        "PHerc0139": {"new": "s0139_new", "old": "s0139_old"},
                    }
                ),
                encoding="utf-8",
            )
            unit_npz = tmp / "unit.npz"
            np.savez(unit_npz, zyx=np.array([[100, 200, 300], [110, 210, 310]], dtype=np.int32))

            orig_np_load = np.load

            def fake_np_load(file, *args, **kwargs):
                if "unit_z05680_05952.npz" in str(file):
                    return orig_np_load(unit_npz, *args, **kwargs)
                return orig_np_load(file, *args, **kwargs)

            rng = np.random.RandomState(7)
            synth_crops = {
                s: rng.randint(0, 256, size=(320, 16, 16), dtype=np.uint8)
                for s in ("PHerc0814", "PHerc1203", "PHerc0139")
            }

            def fake_fetch(scroll, vol, z0, y0, x0, size):
                if vol == "s1203_fail_primary":
                    raise RuntimeError("simulated primary volume error")
                return synth_crops[scroll]

            with (
                patch.object(brs, "OUT_DIR", out_dir),
                patch.object(brs, "CACHE_DIR", cache_dir),
                patch.object(brs, "PAIRS_PATH", pairs_path),
                patch.object(brs.np, "load", side_effect=fake_np_load),
                patch.object(brs.zarr, "open_group", return_value=FastLocalZarrGroup()),
                patch.object(brs, "fetch_or_load_crop", side_effect=fake_fetch),
                patch.object(brs, "open_s3_zarr", return_value=SyntheticS3Volume()),
                patch.object(brs, "normalise_cv2_lut", side_effect=RuntimeError("force l2 lut fallback")),
                patch("sys.stdout", new=io.StringIO()),
            ):
                brs.main()

            r5_rows = list(csv.DictReader((out_dir / "reader_v5_uint8_normalise.csv").open(encoding="utf-8")))
            villa_rows = list(csv.DictReader((out_dir / "villa_intensity_sampling.csv").open(encoding="utf-8")))
            self.assertEqual(len(r5_rows), 6)
            self.assertEqual(len(villa_rows), 7)

            # Also cover re-raise when both primary and 'old' fallback are missing
            pairs_no_old = tmp / "pairs_no_old.json"
            pairs_no_old.write_text(
                json.dumps(
                    {
                        "PHerc0814": {"new": "s1203_fail_primary"},
                        "PHerc1203": {"new": "s1203_old"},
                        "PHerc0139": {"new": "s0139_new"},
                    }
                ),
                encoding="utf-8",
            )
            with (
                patch.object(brs, "OUT_DIR", out_dir),
                patch.object(brs, "CACHE_DIR", cache_dir),
                patch.object(brs, "PAIRS_PATH", pairs_no_old),
                patch.object(brs.np, "load", side_effect=fake_np_load),
                patch.object(brs, "fetch_or_load_crop", side_effect=fake_fetch),
                patch("sys.stdout", new=io.StringIO()),
            ):
                with self.assertRaises(RuntimeError):
                    brs.main()


if __name__ == "__main__":
    unittest.main()
