#!/usr/bin/env python3
"""Render deterministic PNG benchmark charts for the three upstream PRs."""
from __future__ import annotations

import csv
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CHART_DIR = ROOT / "assets" / "charts"

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

BG = "#FFFFFF"
TEXT = "#111827"
MUTED = "#4B5563"
GRID = "#E5E7EB"
BORDER = "#9CA3AF"
BLUE = "#2563EB"
SLATE = "#94A3B8"
GREEN = "#059669"
RED = "#DC2626"


def fnt(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def draw_centered_lines(
    draw: ImageDraw.ImageDraw,
    cx: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: str,
    gap: int = 15,
) -> float:
    cy = y
    for line in text.split("\n"):
        draw.text((cx, cy), line, fill=fill, font=font, anchor="mt")
        cy += gap
    return cy


def draw_legend(draw: ImageDraw.ImageDraw, x: int, y: int, items: list[tuple[str, str]]) -> None:
    cx = x
    f = fnt(14)
    for label, color in items:
        draw.rectangle([cx, y + 2, cx + 16, y + 18], fill=color, outline=TEXT, width=1)
        draw.text((cx + 22, y + 1), label, fill=TEXT, font=f)
        tw = draw.textlength(label, font=f)
        cx += int(tw) + 46


def build_reader_v5_chart() -> Path:
    rows = list(csv.DictReader((DATA_DIR / "reader_v5_uint8_normalise.csv").open()))
    single = [r for r in rows if r["mode"] == "single_tile"]
    pool = [r for r in rows if r["mode"].startswith("pool4_")]

    W, H = 1280, 560
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((40, 24), "reader-v5: Exact 256-bin uint8 Histogram/LUT normalise() vs Stock Sorting", fill=TEXT, font=fnt(22, True))
    d.text((40, 56), "Real 21×384×384 scroll tiles (3,096,576 voxels) · Bit-for-bit identical (max abs diff = 0.0) · Open Data CC BY-NC 4.0", fill=MUTED, font=fnt(14))
    draw_legend(d, 40, 86, [("Stock normalise() (float32/float64 sort)", SLATE), ("This PR (256-bin uint8 cv2.LUT)", BLUE)])

    def grouped_bar(x0, y0, pw, ph, title, labels, v_a, v_b, unit, suffix_fn):
        d.text((x0, y0 - 30), title, fill=TEXT, font=fnt(16, True))
        vmax = max(max(v_a), max(v_b)) * 1.28
        for i in range(5):
            yy = y0 + ph - int(ph * i / 4)
            d.line([(x0, yy), (x0 + pw, yy)], fill=GRID, width=1)
            val = vmax * i / 4
            lbl = f"{val:.0f}" if vmax >= 20 else f"{val:.1f}"
            d.text((x0 - 8, yy - 8), lbl, fill=MUTED, font=fnt(12), anchor="rm")
        d.line([(x0, y0), (x0, y0 + ph), (x0 + pw, y0 + ph)], fill=BORDER, width=2)
        n = len(labels)
        slot = pw / n
        bw = min(44, int(slot * 0.29))
        for i, lbl in enumerate(labels):
            cx = int(x0 + slot * (i + 0.5))
            ha = max(2, int(ph * v_a[i] / vmax))
            hb = max(2, int(ph * v_b[i] / vmax))
            d.rectangle([cx - bw - 4, y0 + ph - ha, cx - 4, y0 + ph], fill=SLATE)
            d.rectangle([cx + 4, y0 + ph - hb, cx + bw + 4, y0 + ph], fill=BLUE)
            d.text((cx - bw // 2 - 4, y0 + ph - ha - 14), f"{v_a[i]:.1f}", fill=MUTED, font=fnt(11), anchor="mm")
            d.text((cx + bw // 2 + 4, y0 + ph - hb - 14), f"{v_b[i]:.1f}", fill=BLUE, font=fnt(11, True), anchor="mm")
            ny = draw_centered_lines(d, cx, y0 + ph + 8, lbl, fnt(12), TEXT, gap=15)
            tag = suffix_fn(i)
            if tag:
                d.text((cx, ny + 3), tag, fill=GREEN, font=fnt(12, True), anchor="mt")
        d.text((x0, y0 + ph + 56), unit, fill=MUTED, font=fnt(12))

    ram_note = (
        f"Peak traced alloc / tile: {single[0]['orig_peak_mb']} MB → {single[0]['fast_peak_mb']} MB ({single[0]['ram_reduction_x']}× lower)"
        if single else ""
    )
    grouped_bar(
        75, 160, 510, 280,
        "Single-tile p50 latency (30 runs / scroll)",
        [r["scroll"] for r in single],
        [float(r["orig_p50_ms"]) for r in single],
        [float(r["fast_p50_ms"]) for r in single],
        "Latency (ms, lower is better)",
        lambda i: f"{float(single[i]['speedup_p50']):.1f}× faster",
    )
    grouped_bar(
        695, 160, 540, 280,
        "4-thread batch prep p50 latency (infer.py pool)",
        [f"--passes {r['mode'].split('_')[-1]}\n({r['tiles']} tiles)" for r in pool],
        [float(r["orig_p50_ms"]) for r in pool],
        [float(r["fast_p50_ms"]) for r in pool],
        "Batch wall time (ms, lower is better)",
        lambda i: f"{float(pool[i]['speedup_p50']):.1f}× faster",
    )
    if ram_note:
        d.text((40, 520), ram_note, fill=MUTED, font=fnt(13))

    out = CHART_DIR / "reader-v5-uint8-normalise.png"
    img.save(out)
    return out


def build_villa_chart() -> Path:
    rows = list(csv.DictReader((DATA_DIR / "villa_intensity_sampling.csv").open()))
    local2 = [r for r in rows if r["mode"] == "local_zarr_2000"]
    s3 = [r for r in rows if r["mode"] == "live_s3_http_100"]

    W, H = 1280, 560
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((40, 24), "ScrollPrize/villa: Chunk-Grouped Zarr Sampling + Exact uint8 Stats", fill=TEXT, font=fnt(22, True))
    d.text((40, 56), "Real 384³ uint8 Zarr crops (27 chunks of 128³) + live S3 HTTP (PHerc0814) · Open Data CC BY-NC 4.0", fill=MUTED, font=fnt(14))
    draw_legend(d, 40, 86, [("Stock single-voxel Zarr reads", SLATE), ("This PR (chunk-grouped + 256-bin uint8)", GREEN)])

    def log_bar_panel(x0, y0, pw, ph, title, labels, va, vb, footer, log_min, log_max, tag_fn, fmt_fn):
        d.text((x0, y0 - 30), title, fill=TEXT, font=fnt(16, True))
        span = log_max - log_min
        for exp in range(int(math.ceil(log_min)), int(math.floor(log_max)) + 1):
            yy = y0 + ph - int(ph * (exp - log_min) / span)
            d.line([(x0, yy), (x0 + pw, yy)], fill=GRID, width=1)
            d.text((x0 - 8, yy - 8), f"10^{exp}", fill=MUTED, font=fnt(12), anchor="rm")
        d.line([(x0, y0), (x0, y0 + ph), (x0 + pw, y0 + ph)], fill=BORDER, width=2)
        n = len(labels)
        slot = pw / n
        bw = min(44, int(slot * 0.28))
        for i, lbl in enumerate(labels):
            cx = int(x0 + slot * (i + 0.5))
            ha = max(3, int(ph * (math.log10(max(va[i], 10 ** log_min)) - log_min) / span))
            hb = max(3, int(ph * (math.log10(max(vb[i], 10 ** log_min)) - log_min) / span))
            d.rectangle([cx - bw - 4, y0 + ph - ha, cx - 4, y0 + ph], fill=SLATE)
            d.rectangle([cx + 4, y0 + ph - hb, cx + bw + 4, y0 + ph], fill=GREEN)
            d.text((cx - bw // 2 - 4, y0 + ph - ha - 14), fmt_fn(va[i]), fill=MUTED, font=fnt(11), anchor="mm")
            d.text((cx + bw // 2 + 4, y0 + ph - hb - 14), fmt_fn(vb[i]), fill=GREEN, font=fnt(11, True), anchor="mm")
            ny = draw_centered_lines(d, cx, y0 + ph + 8, lbl, fnt(12), TEXT, gap=15)
            tag = tag_fn(i)
            if tag:
                d.text((cx, ny + 3), tag, fill=GREEN, font=fnt(12, True), anchor="mt")
        d.text((x0, y0 + ph + 58), footer, fill=MUTED, font=fnt(12))

    left_rows = local2 + s3
    left_labels = [f"{r['scroll']}\n2k local" for r in local2] + [f"{r['scroll']}\n100 S3 HTTP" for r in s3]
    log_bar_panel(
        80, 160, 520, 280,
        "Sampling + stats wall time (ms, log scale)",
        left_labels,
        [float(r["orig_p50_ms"]) for r in left_rows],
        [float(r["fast_p50_ms"]) for r in left_rows],
        "Lower is better · Same RNG seeds",
        1.5, 5.0,
        lambda i: f"{float(left_rows[i]['speedup_p50']):.1f}×",
        lambda v: f"{v:.0f}" if v >= 10 else f"{v:.1f}",
    )

    right_rows = local2 + s3
    right_labels = [f"{r['scroll']}\n2k local" for r in local2] + [f"{r['scroll']}\n100 S3 HTTP" for r in s3]
    log_bar_panel(
        700, 160, 530, 280,
        "Zarr __getitem__ chunk reads (count, log scale)",
        right_labels,
        [float(r["orig_reads"]) for r in right_rows],
        [float(r["fast_reads"]) for r in right_rows],
        "Lower is better · Each touched chunk read at most once",
        1.0, 4.0,
        lambda i: f"{int(right_rows[i]['orig_reads']) / int(right_rows[i]['fast_reads']):.1f}× fewer",
        lambda v: f"{int(v):,}",
    )

    max_diff = max(float(r["max_stat_diff"]) for r in rows)
    d.text((40, 520), f"Max stat diff (mean/std/min/max/median/p0.5/p99.5): {max_diff:.2e} (float64 moments) · Sparse foreground fallback avoids full-volume [:].", fill=MUTED, font=fnt(13))

    out = CHART_DIR / "villa-intensity-sampling.png"
    img.save(out)
    return out


def build_pytorch_xla_chart() -> Path:
    W, H = 1280, 560
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((40, 24), "pytorch/xla: Propagating mat_mul_precision() to ConvTranspose & Conv Backward", fill=TEXT, font=fnt(22, True))
    d.text((40, 56), "Cloud TPU v5e (PyTorch 2.9.0, PyTorch/XLA 2.9.0, libtpu 0.0.21) · Single-layer probe, DRUNet (PHerc. 139) & PHerc. 172", fill=MUTED, font=fnt(14))
    draw_legend(d, 40, 86, [("Stock set_mat_mul_precision('highest') (unmarked)", RED), ("With HIGHEST propagated to adjoint/transposed conv", GREEN)])

    items = [
        ("Conv3d fwd\n(control)", 9.85e-3, 6.87e-7, "14,338×\n(already marked)"),
        ("Conv3d bwd\ninput_grad", 4.09e-4, 2.15e-8, "19,023×\n(37,800× MAE)"),
        ("Conv3d bwd\nweight_grad", 1.96e-2, 2.50e-6, "7,840×\n(18,900× MAE)"),
        ("DRUNet 64c\nPHerc. 139", 4.16e-4, 5.36e-7, "776×\n(926× MAE)"),
    ]
    x0, y0, pw, ph = 85, 160, 720, 280
    d.text((x0, y0 - 30), "Max absolute error vs FP64 / FP32 CPU (log scale)", fill=TEXT, font=fnt(16, True))
    log_min, log_max = -8.5, -1.0
    span = log_max - log_min
    for exp in range(-8, 0):
        yy = y0 + ph - int(ph * (exp - log_min) / span)
        d.line([(x0, yy), (x0 + pw, yy)], fill=GRID, width=1)
        d.text((x0 - 8, yy - 8), f"1e{exp}", fill=MUTED, font=fnt(12), anchor="rm")
    d.line([(x0, y0), (x0, y0 + ph), (x0 + pw, y0 + ph)], fill=BORDER, width=2)
    slot = pw / len(items)
    bw = 44
    for i, (lbl, va, vb, tag) in enumerate(items):
        cx = int(x0 + slot * (i + 0.5))
        ha = max(3, int(ph * (math.log10(va) - log_min) / span))
        hb = max(3, int(ph * (math.log10(vb) - log_min) / span))
        d.rectangle([cx - bw - 4, y0 + ph - ha, cx - 4, y0 + ph], fill=RED)
        d.rectangle([cx + 4, y0 + ph - hb, cx + bw + 4, y0 + ph], fill=GREEN)
        d.text((cx - bw // 2 - 4, y0 + ph - ha - 14), f"{va:.1e}", fill=RED, font=fnt(10, True), anchor="mm")
        d.text((cx + bw // 2 + 4, y0 + ph - hb - 14), f"{vb:.1e}", fill=GREEN, font=fnt(10, True), anchor="mm")
        ny = draw_centered_lines(d, cx, y0 + ph + 8, lbl, fnt(12), TEXT, gap=15)
        draw_centered_lines(d, cx, ny + 2, tag, fnt(11, True), GREEN, gap=14)

    rx0, ry0, rpw, rph = 890, 160, 330, 280
    d.text((rx0, ry0 - 30), "PHerc. 172 flips vs FP32 CPU", fill=TEXT, font=fnt(16, True))
    vmax = 520
    for i in range(5):
        yy = ry0 + rph - int(rph * i / 4)
        d.line([(rx0, yy), (rx0 + rpw, yy)], fill=GRID, width=1)
        d.text((rx0 - 8, yy - 8), f"{int(vmax * i / 4)}", fill=MUTED, font=fnt(12), anchor="rm")
    d.line([(rx0, ry0), (rx0, ry0 + rph), (rx0 + rpw, ry0 + rph)], fill=BORDER, width=2)
    bars = [("Stock highest\n(172/178 marked)", 441, RED), ("Repaired highest\n(178/178 marked)", 11, GREEN)]
    slot = rpw / 2
    for i, (lbl, val, col) in enumerate(bars):
        cx = int(rx0 + slot * (i + 0.5))
        hb = max(4, int(rph * val / vmax))
        d.rectangle([cx - 42, ry0 + rph - hb, cx + 42, ry0 + rph], fill=col)
        d.text((cx, ry0 + rph - hb - 14), f"{val} flips", fill=col, font=fnt(13, True), anchor="mm")
        draw_centered_lines(d, cx, ry0 + rph + 8, lbl, fnt(12), TEXT, gap=15)
    d.text((rx0 + rpw // 2, ry0 + rph + 50), "40.1× fewer flips (Dice 0.086202 → 0.086212)", fill=GREEN, font=fnt(12, True), anchor="mt")

    d.text((40, 520), "Root cause: MakeXlaBackpropInputConvOp / MakeXlaBackpropFilterConvOp read TF2XLA's tensor_float_32_execution_enabled(), ignoring XlaHelpers::mat_mul_precision().", fill=MUTED, font=fnt(13))

    out = CHART_DIR / "pytorch-xla-conv-precision.png"
    img.save(out)
    return out


def main() -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    for fn in (build_reader_v5_chart, build_villa_chart, build_pytorch_xla_chart):
        p = fn()
        print(f"wrote {p} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
