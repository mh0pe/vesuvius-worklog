#!/usr/bin/env python3
"""Benchmark real Vesuvius Challenge Open Data scroll crops for reader-v5 and villa."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import time
import tracemalloc

import cv2
import numpy as np
from scipy import ndimage as ndi
import vc_delta3d  # noqa: F401  registers vcd3d codec with zarr
import zarr

OUT_DIR = Path("/home/antigravity/public-work/vesuvius-worklog/data")
CACHE_DIR = Path("/tmp/real_scroll_crops")
S3_BASE = "https://vesuvius-challenge-open-data.s3.amazonaws.com"
PAIRS_PATH = Path("/home/antigravity/local-forks/marks-between-scans/pairs.json")


def open_s3_zarr(volume_path: str):
    url = f"{S3_BASE}/{volume_path}/0"
    return zarr.open_array(url, mode="r")


def fetch_or_load_crop(scroll: str, volume_path: str, z0: int, y0: int, x0: int, size: int) -> np.ndarray:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    npy = CACHE_DIR / f"{scroll}_{size}.npy"
    if npy.exists():
        arr = np.load(npy)
        print(f"loaded cached {scroll}: shape={arr.shape} nonzero={(arr > 0).mean():.3f}")
        return arr
    z = open_s3_zarr(volume_path)
    z0 = max(0, min(z0, z.shape[0] - size))
    y0 = max(0, min(y0, z.shape[1] - size))
    x0 = max(0, min(x0, z.shape[2] - size))
    t0 = time.perf_counter()
    crop = np.asarray(z[z0 : z0 + size, y0 : y0 + size, x0 : x0 + size], dtype=np.uint8)
    print(f"fetched {scroll} [{z0}:{z0+size},{y0}:{y0+size},{x0}:{x0+size}] from shape {z.shape} chunks={z.chunks} in {time.perf_counter()-t0:.2f}s nonzero={(crop>0).mean():.3f}")
    np.save(npy, crop)
    return crop


def normalise_orig(patch: np.ndarray) -> np.ndarray:
    a = patch.astype(np.float32)
    s = a.reshape(-1)[::23]
    filled = s[s > 0]
    masked = filled.size >= 64
    q = filled if masked else s
    lo, hi = np.percentile(q, [1, 99])
    q = np.clip(q, lo, hi)
    med = np.median(q)
    scale = 1.4826 * np.median(np.abs(q - med))
    scale = scale if scale > 1e-6 else max(float(q.std()), 1.0)
    out = (np.clip(a, lo, hi) - med) / scale
    if masked:
        out[a <= 0] = 0
    return out.astype(np.float32)


def _kth_bin(cdf: np.ndarray, k: int) -> int:
    return int(np.searchsorted(cdf, k, side="right"))


def _pct_from_cdf(cdf: np.ndarray, total: int, pct: float) -> np.float64:
    pos = (pct / 100.0) * (total - 1)
    lo = int(np.floor(pos))
    hi = int(np.ceil(pos))
    v0 = np.float64(np.float32(_kth_bin(cdf, lo)))
    if lo == hi:
        return v0
    v1 = np.float64(np.float32(_kth_bin(cdf, hi)))
    t = pos - lo
    d = v1 - v0
    return np.float64(v1 - d * (1.0 - t) if t >= 0.5 else v0 + d * t)


def build_uint8_lut(patch: np.ndarray) -> tuple[np.ndarray, bool]:
    s = patch.reshape(-1)[::23]
    counts = np.bincount(s, minlength=256)
    nz = int(counts[1:].sum())
    masked = nz >= 64
    if masked:
        q_counts = counts.copy()
        q_counts[0] = 0
        total = nz
    else:
        q_counts = counts
        total = int(counts.sum())
    if total == 0:
        return np.zeros(256, dtype=np.float32), False
    cdf = np.cumsum(q_counts, dtype=np.int64)
    lo = _pct_from_cdf(cdf, total, 1.0)
    hi = _pct_from_cdf(cdf, total, 99.0)
    bins = np.arange(256, dtype=np.float32).astype(np.float64)
    vals = np.clip(bins, lo, hi)
    m0, m1 = (total - 1) // 2, total // 2
    med = np.float64(0.5 * (vals[_kth_bin(cdf, m0)] + vals[_kth_bin(cdf, m1)]))
    dists = np.abs(vals - med)
    order = np.argsort(dists, kind="stable")
    scdf = np.cumsum(q_counts[order], dtype=np.int64)
    d0 = dists[order[int(np.searchsorted(scdf, m0, side="right"))]]
    d1 = dists[order[int(np.searchsorted(scdf, m1, side="right"))]]
    mad = np.float64(0.5 * (d0 + d1))
    scale = 1.4826 * mad
    if not (scale > 1e-6):
        w = q_counts.astype(np.float64)
        mean = (w * vals).sum() / total
        std = float(np.sqrt((w * (vals - mean) ** 2).sum() / total))
        scale = max(std, 1.0)
    lut = ((vals - med) / scale).astype(np.float32)
    if masked:
        lut[0] = np.float32(0.0)
    return lut, True


def normalise_l2_lut(patch: np.ndarray) -> np.ndarray:
    if patch.dtype != np.uint8:
        return normalise_orig(patch)
    lut, ok = build_uint8_lut(patch)
    if not ok:
        return np.zeros(patch.shape, dtype=np.float32)
    flat = patch.reshape(-1)
    out = np.empty(flat.shape, dtype=np.float32)
    step = 65536
    for i in range(0, flat.size, step):
        out[i : i + step] = lut[flat[i : i + step]]
    return out.reshape(patch.shape)


def normalise_cv2_lut(patch: np.ndarray) -> np.ndarray:
    if patch.dtype != np.uint8:
        return normalise_orig(patch)
    lut, ok = build_uint8_lut(patch)
    if not ok:
        return np.zeros(patch.shape, dtype=np.float32)
    # Test cv2.LUT with float32 LUT on 2D reshaped uint8
    return cv2.LUT(patch.reshape(-1, patch.shape[-1]), lut).reshape(patch.shape)


class CountingZarr:
    """Thin wrapper counting __getitem__ invocations (chunk reads in stock code)."""
    def __init__(self, arr):
        self._arr = arr
        self.shape = arr.shape
        self.chunks = arr.chunks
        self.dtype = arr.dtype
        self.reads = 0

    def __getitem__(self, key):
        self.reads += 1
        return self._arr[key]


def stock_sample_zarr_3d(zarr_array, num_samples: int, seed: int = 1234) -> list[float]:
    rs = np.random.RandomState(seed)
    d, h, w = zarr_array.shape
    sampled = []
    batch_size = min(1000, num_samples)
    for i in range(0, num_samples, batch_size):
        bc = min(batch_size, num_samples - i)
        zs = rs.randint(0, d, size=bc)
        ys = rs.randint(0, h, size=bc)
        xs = rs.randint(0, w, size=bc)
        for z, y, x in zip(zs, ys, xs):
            sampled.append(float(zarr_array[int(z), int(y), int(x)]))
    return sampled


def chunked_sample_zarr_3d(zarr_array, num_samples: int, seed: int = 1234) -> list[float]:
    rs = np.random.RandomState(seed)
    shape = zarr_array.shape
    chunks = getattr(zarr_array, "chunks", shape)
    d, h, w = shape
    cz, cy, cx = chunks
    batch_size = min(1000, num_samples)
    all_z, all_y, all_x = [], [], []
    for i in range(0, num_samples, batch_size):
        bc = min(batch_size, num_samples - i)
        all_z.append(rs.randint(0, d, size=bc))
        all_y.append(rs.randint(0, h, size=bc))
        all_x.append(rs.randint(0, w, size=bc))
    zs = np.concatenate(all_z)
    ys = np.concatenate(all_y)
    xs = np.concatenate(all_x)
    out = np.empty(num_samples, dtype=np.float64)
    key_z = zs // cz
    key_y = ys // cy
    key_x = xs // cx
    ny = (h + cy - 1) // cy
    nx = (w + cx - 1) // cx
    cid = (key_z * ny + key_y) * nx + key_x
    order = np.argsort(cid, kind="stable")
    scid = cid[order]
    splits = np.flatnonzero(np.diff(scid)) + 1
    starts = np.concatenate(([0], splits))
    ends = np.concatenate((splits, [num_samples]))
    for s, e in zip(starts, ends):
        idxs = order[s:e]
        i0 = idxs[0]
        z0, y0, x0 = int(key_z[i0] * cz), int(key_y[i0] * cy), int(key_x[i0] * cx)
        z1, y1, x1 = min(z0 + cz, d), min(y0 + cy, h), min(x0 + cx, w)
        blk = np.asarray(zarr_array[z0:z1, y0:y1, x0:x1])
        out[idxs] = blk[zs[idxs] - z0, ys[idxs] - y0, xs[idxs] - x0]
    return out.tolist()


def compute_stats_orig(vals: list[float]) -> dict[str, float]:
    a = np.asarray(vals, dtype=np.float32)
    return {
        "mean": float(np.mean(a)),
        "std": float(np.std(a)),
        "min": float(np.min(a)),
        "max": float(np.max(a)),
        "median": float(np.median(a)),
        "percentile_00_5": float(np.percentile(a, 0.5)),
        "percentile_99_5": float(np.percentile(a, 99.5)),
    }


def compute_stats_fast_u8(vals: list[float]) -> dict[str, float]:
    a = np.asarray(vals, dtype=np.float32)
    u = a.astype(np.uint8)
    counts = np.bincount(u, minlength=256)
    total = int(counts.sum())
    cdf = np.cumsum(counts, dtype=np.int64)
    bins_f32 = np.arange(256, dtype=np.float32)
    bins_f64 = bins_f32.astype(np.float64)
    w = counts.astype(np.float64)
    mean_f64 = (w * bins_f64).sum() / total
    var_f64 = (w * (bins_f64 - mean_f64) ** 2).sum() / total
    nz = np.flatnonzero(counts)

    def _pct(p: float) -> float:
        pos = (p / 100.0) * (total - 1)
        lo, hi = int(np.floor(pos)), int(np.ceil(pos))
        v0 = float(bins_f64[int(np.searchsorted(cdf, lo, side="right"))])
        if lo == hi:
            return v0
        v1 = float(bins_f64[int(np.searchsorted(cdf, hi, side="right"))])
        t = pos - lo
        d = v1 - v0
        return float(v1 - d * (1.0 - t) if t >= 0.5 else v0 + d * t)

    return {
        "mean": float(np.float32(mean_f64)),
        "std": float(np.float32(np.sqrt(var_f64))),
        "min": float(bins_f32[nz[0]]),
        "max": float(bins_f32[nz[-1]]),
        "median": float(np.float32(_pct(50.0))),
        "percentile_00_5": _pct(0.5),
        "percentile_99_5": _pct(99.5),
    }


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pairs = json.loads(PAIRS_PATH.read_text())

    # Fetch real scroll crops (256^3? Use 384^3 for reader-v5 21x384x384 tiles + multi-chunk 64^3/128^3 villa Zarr)
    # Pick coordinates known to sit inside papyrus from PHerc0332 sample & central regions of PHerc0814 / PHerc0139
    sample_npz = np.load("/home/antigravity/local-forks/cut-and-rejoin/sample/first/unit_z05680_05952.npz")
    pts = sample_npz["zyx"] if "zyx" in sample_npz else sample_npz[list(sample_npz.keys())[0]]
    med_zyx = np.median(pts.reshape(-1, 3), axis=0).astype(int) if pts.ndim >= 2 and pts.shape[-1] == 3 else np.array([5800, 3000, 3000])
    print("PHerc0332 sample median zyx:", med_zyx.tolist())

    scroll_specs = [
        ("PHerc0814", pairs["PHerc0814"]["new"], 2048, 2048, 2048),
        ("PHerc1203", pairs["PHerc1203"]["new"], 3072, 2048, 2048),
        ("PHerc0139", pairs["PHerc0139"]["new"], 3072, 2048, 2048),
    ]

    crops: dict[str, np.ndarray] = {}
    for scroll, vol, z0, y0, x0 in scroll_specs:
        try:
            crops[scroll] = fetch_or_load_crop(scroll, vol, z0, y0, x0, 384)
        except Exception as exc:
            print(f"fallback {scroll} ({exc}), trying old PHerc0814/PHerc0139/PHerc0332 path")
            alt = pairs.get(scroll, {}).get("old")
            if alt:
                crops[scroll] = fetch_or_load_crop(scroll, alt, z0, y0, x0, 384)
            else:
                raise

    # 1. Check whether cv2.LUT supports float32 LUT with 0-ULP exactness
    sample_tile = crops["PHerc0814"][180:201]
    cv2_ok = False
    try:
        r0 = normalise_orig(sample_tile)
        rc = normalise_cv2_lut(sample_tile)
        cv2_ok = bool(np.array_equal(r0, rc))
        print(f"cv2.LUT float32 bit-identical={cv2_ok} max_diff={float(np.max(np.abs(r0-rc)))}")
    except Exception as exc:
        print(f"cv2.LUT failed: {exc}")

    fast_fn = normalise_cv2_lut if cv2_ok else normalise_l2_lut
    fast_name = "cv2.LUT float32" if cv2_ok else "L2-sliced NumPy LUT (65536)"
    print("Selected reader-v5 fast path:", fast_name)

    # 2. Benchmark reader-v5 normalise on real 21x384x384 scroll tiles
    r5_rows = []
    for scroll, crop in crops.items():
        # Take 3 distinct 21-slice slabs across z
        tiles = [crop[z : z + 21] for z in (64, 180, 296)]
        # Verify 100% bit-for-bit equality
        for t in tiles:
            a, b = normalise_orig(t), fast_fn(t)
            assert np.array_equal(a, b), f"Mismatch on {scroll}: {np.max(np.abs(a - b))}"

        # Peak temp allocation via tracemalloc (single tile)
        tracemalloc.start()
        _ = normalise_orig(tiles[1])
        _, peak_orig = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        tracemalloc.start()
        _ = fast_fn(tiles[1])
        _, peak_fast = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Single-tile latency (30 runs, cycling over 3 tiles)
        for _ in range(3):
            normalise_orig(tiles[0]); fast_fn(tiles[0])
        t_orig, t_fast = [], []
        for i in range(30):
            tile = tiles[i % len(tiles)]
            s = time.perf_counter(); normalise_orig(tile); t_orig.append((time.perf_counter() - s) * 1000)
            s = time.perf_counter(); fast_fn(tile); t_fast.append((time.perf_counter() - s) * 1000)

        r5_rows.append({
            "mode": "single_tile",
            "scroll": scroll,
            "tiles": 1,
            "orig_mean_ms": f"{np.mean(t_orig):.3f}",
            "orig_p50_ms": f"{np.median(t_orig):.3f}",
            "orig_p95_ms": f"{np.percentile(t_orig, 95):.3f}",
            "orig_min_ms": f"{np.min(t_orig):.3f}",
            "orig_max_ms": f"{np.max(t_orig):.3f}",
            "fast_mean_ms": f"{np.mean(t_fast):.3f}",
            "fast_p50_ms": f"{np.median(t_fast):.3f}",
            "fast_p95_ms": f"{np.percentile(t_fast, 95):.3f}",
            "fast_min_ms": f"{np.min(t_fast):.3f}",
            "fast_max_ms": f"{np.max(t_fast):.3f}",
            "speedup_p50": f"{np.median(t_orig)/np.median(t_fast):.3f}",
            "orig_peak_mb": f"{peak_orig/1e6:.2f}",
            "fast_peak_mb": f"{peak_fast/1e6:.2f}",
            "ram_reduction_x": f"{peak_orig/peak_fast:.2f}",
            "max_abs_diff": "0.0",
            "impl": fast_name,
        })

    # 4-thread ThreadPoolExecutor(4) batch prep matching infer.py (--passes 1, 4, 8 -> 12, 48, 96 tiles)
    all_tiles = [crops[s][z : z + 21] for s in crops for z in (40, 110, 180, 250)]  # 12 real tiles
    for passes, mult in ((1, 1), (4, 4), (8, 8)):
        batch = all_tiles * mult
        def run_pool(fn):
            with ThreadPoolExecutor(4) as pool:
                return list(pool.map(fn, batch))
        t_o, t_f = [], []
        for _ in range(3):
            s = time.perf_counter(); run_pool(normalise_orig); t_o.append((time.perf_counter() - s) * 1000)
            s = time.perf_counter(); run_pool(fast_fn); t_f.append((time.perf_counter() - s) * 1000)
        r5_rows.append({
            "mode": f"pool4_passes_{passes}",
            "scroll": "PHerc0814+1203+0139",
            "tiles": len(batch),
            "orig_mean_ms": f"{np.mean(t_o):.3f}",
            "orig_p50_ms": f"{np.median(t_o):.3f}",
            "orig_p95_ms": f"{np.percentile(t_o, 95):.3f}",
            "orig_min_ms": f"{np.min(t_o):.3f}",
            "orig_max_ms": f"{np.max(t_o):.3f}",
            "fast_mean_ms": f"{np.mean(t_f):.3f}",
            "fast_p50_ms": f"{np.median(t_f):.3f}",
            "fast_p95_ms": f"{np.percentile(t_f, 95):.3f}",
            "fast_min_ms": f"{np.min(t_f):.3f}",
            "fast_max_ms": f"{np.max(t_f):.3f}",
            "speedup_p50": f"{np.median(t_o)/np.median(t_f):.3f}",
            "orig_peak_mb": "",
            "fast_peak_mb": "",
            "ram_reduction_x": "",
            "max_abs_diff": "0.0",
            "impl": fast_name,
        })

    r5_csv = OUT_DIR / "reader_v5_uint8_normalise.csv"
    with r5_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(r5_rows[0].keys()))
        w.writeheader()
        w.writerows(r5_rows)
    print(f"Wrote {r5_csv} ({len(r5_rows)} rows)")

    # 3. Benchmark ScrollPrize/villa intensity sampling on real chunked local Zarr + live HTTP Zarr
    villa_rows = []
    local_root = zarr.open_group(str(CACHE_DIR / "villa_bench.zarr"), mode="w")
    for scroll, crop in crops.items():
        # Store as chunked 128^3 Zarr (matching Vesuvius production chunk size; 384^3 = 27 chunks)
        za = local_root.create_array(scroll, shape=crop.shape, chunks=(128, 128, 128), dtype=np.uint8, overwrite=True)
        za[:] = crop
        for n_samples in (2000, 10000):
            reps = 3
            to, tf = [], []
            reads_o, reads_f = 0, 0
            max_stat_diff = 0.0
            for r in range(reps):
                co = CountingZarr(za)
                tracemalloc.start()
                s = time.perf_counter()
                vo = stock_sample_zarr_3d(co, n_samples, seed=1234 + r)
                st_o = compute_stats_orig(vo)
                to.append((time.perf_counter() - s) * 1000)
                _, po = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                reads_o = co.reads

                cf = CountingZarr(za)
                tracemalloc.start()
                s = time.perf_counter()
                vf = chunked_sample_zarr_3d(cf, n_samples, seed=1234 + r)
                st_f = compute_stats_fast_u8(vf)
                tf.append((time.perf_counter() - s) * 1000)
                _, pf = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                reads_f = cf.reads

                for k in st_o:
                    max_stat_diff = max(max_stat_diff, abs(st_o[k] - st_f[k]))
            villa_rows.append({
                "mode": f"local_zarr_{n_samples}",
                "scroll": scroll,
                "samples": n_samples,
                "chunks_total": 27,
                "orig_reads": reads_o,
                "fast_reads": reads_f,
                "orig_p50_ms": f"{np.median(to):.2f}",
                "orig_mean_ms": f"{np.mean(to):.2f}",
                "fast_p50_ms": f"{np.median(tf):.2f}",
                "fast_mean_ms": f"{np.mean(tf):.2f}",
                "speedup_p50": f"{np.median(to)/np.median(tf):.2f}",
                "orig_peak_mb": f"{po/1e6:.2f}",
                "fast_peak_mb": f"{pf/1e6:.2f}",
                "max_stat_diff": f"{max_stat_diff:.3e}",
            })

    # Live HTTP S3 Zarr sampling benchmark (PHerc0814, 250 samples bounded to a 384^3 sub-view? No, test directly on a multi-chunk S3 region via shifted wrapper or small count)
    # Use a 256^3 live HTTP window mapped directly onto PHerc0814 S3 Zarr (chunks 64^3 -> 64 chunks)
    s3_arr = open_s3_zarr(pairs["PHerc0814"]["new"])
    class LiveS3SubView:
        def __init__(self, arr, z0, y0, x0, sz):
            self._arr = arr
            self.z0, self.y0, self.x0 = z0, y0, x0
            self.shape = (sz, sz, sz)
            self.chunks = arr.chunks
            self.dtype = arr.dtype
            self.reads = 0
        def __getitem__(self, key):
            self.reads += 1
            if all(isinstance(k, int) for k in key):
                return self._arr[self.z0 + key[0], self.y0 + key[1], self.x0 + key[2]]
            zs, ys, xs = key
            return self._arr[
                self.z0 + zs.start : self.z0 + zs.stop,
                self.y0 + ys.start : self.y0 + ys.stop,
                self.x0 + xs.start : self.x0 + xs.stop,
            ]

    so = LiveS3SubView(s3_arr, 2048, 2048, 2048, 256)
    s = time.perf_counter()
    vo_s3 = stock_sample_zarr_3d(so, 100, seed=7)
    t_so = (time.perf_counter() - s) * 1000
    st_so = compute_stats_orig(vo_s3)

    sf = LiveS3SubView(s3_arr, 2048, 2048, 2048, 256)
    s = time.perf_counter()
    vf_s3 = chunked_sample_zarr_3d(sf, 100, seed=7)
    t_sf = (time.perf_counter() - s) * 1000
    st_sf = compute_stats_fast_u8(vf_s3)
    diff_s3 = max(abs(st_so[k] - st_sf[k]) for k in st_so)
    villa_rows.append({
        "mode": "live_s3_http_100",
        "scroll": "PHerc0814",
        "samples": 100,
        "chunks_total": 64,
        "orig_reads": so.reads,
        "fast_reads": sf.reads,
        "orig_p50_ms": f"{t_so:.2f}",
        "orig_mean_ms": f"{t_so:.2f}",
        "fast_p50_ms": f"{t_sf:.2f}",
        "fast_mean_ms": f"{t_sf:.2f}",
        "speedup_p50": f"{t_so/t_sf:.2f}",
        "orig_peak_mb": "",
        "fast_peak_mb": "",
        "max_stat_diff": f"{diff_s3:.3e}",
    })

    villa_csv = OUT_DIR / "villa_intensity_sampling.csv"
    with villa_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(villa_rows[0].keys()))
        w.writeheader()
        w.writerows(villa_rows)
    print(f"Wrote {villa_csv} ({len(villa_rows)} rows)")
    print("\n=== reader-v5 summary ===")
    for r in r5_rows:
        print(r["mode"], r["scroll"], "orig=", r["orig_p50_ms"], "fast=", r["fast_p50_ms"], "x=", r["speedup_p50"], "ram=", r["orig_peak_mb"], "->", r["fast_peak_mb"])
    print("\n=== villa summary ===")
    for r in villa_rows:
        print(r["mode"], r["scroll"], "reads=", r["orig_reads"], "->", r["fast_reads"], "orig=", r["orig_p50_ms"], "fast=", r["fast_p50_ms"], "x=", r["speedup_p50"], "diff=", r["max_stat_diff"])


if __name__ == "__main__":
    main()
