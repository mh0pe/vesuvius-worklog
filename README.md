# Vesuvius Challenge Work Log

Rolling 3-month changelog and public asset catalog of my Vesuvius Challenge repositories, Hugging Face models/datasets, pull requests, and reproducible benchmarks, indexed hourly by GitHub Actions from [`worklog.toml`](worklog.toml) and live GitHub/Hugging Face public APIs.

## Owned Repositories & Public Assets

<!-- CATALOG:START -->
### GitHub Repositories

| Repository | License | Summary |
|---|---|---|
| [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) | MIT | Two-trace layer-switch cutter and joiner into larger tifxyz sheets, evaluated against ATLAS-30K. |
| [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) | MIT | Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and on-card cutter (7.2–7.7x faster at 5 depths). |
| [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) | MIT | Local sub-voxel registration transferring traced tifxyz sheets to rebuilt vctomo-pag1000 scans (0.19 vox pooled p90 across 1,047 sites). |
| [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) | MIT | Shared `vesuvius_core` package, portable C/OpenMP CT kernels, refcounted segment reader, memory guard, and Stage-2 tile screening (formerly `mh0pe/verda-offload`). |
| [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) | Unlicensed | Agent skill for reviewing Herculaneum ink maps and testing Greek letter/word hypotheses against image and language controls. |
| [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) | MIT | Rolling 3-month public changelog, owned asset catalog, formal equivalence receipts, and upstream benchmark archive. |

### Hugging Face Models & Datasets

| Asset | Kind | License | Summary |
|---|---|---|---|
| [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) | Dataset | MIT | Crosswalk table linking Qualzz20's ATLAS-30K layouts to Forrest McDonald's 29,359 public prediction canvases across 36 specimens. |
| [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) | Dataset | CC BY-NC 4.0 | Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 3D volume coordinate mappings and support masks). |
| [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) | Model | CC BY-NC 4.0 | Frozen Dec 23, 2026 4-fold Greek letter recognition model (24 Greek letters + blank class, 4.82M params/checkpoint, ONNX/Safetensors). |
| [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) | Model | CC BY-NC 4.0 | Paired and single-view research adapters on frozen B2 features for damaged Greek letter crops (1,022 / 1,440 vs 730 / 1,440 baseline). |
<!-- CATALOG:END -->

<!-- WORKLOG:START -->
_Last synced: 2026-12-31 22:07 UTC · Rolling window: October 2026 – December 2026_

## December 2026

### [DomRusso2/reader-v5](https://github.com/DomRusso2/reader-v5) (Upstream contribution)
_Reader V5 3D ink detection network and CLI._

- `2026-12-31` **[open]** [#4](https://github.com/DomRusso2/reader-v5/pull/4) — Exact uint8 histogram and cv2.LUT fast path for normalise() (13.8-14.5x faster, bit-identical)

### [pytorch/xla](https://github.com/pytorch/xla) (Upstream contribution)
_PyTorch/XLA compiler lowering (affects TPU transposed and backward convolutions)._

- `2026-12-31` **[open]** [#9779](https://github.com/pytorch/xla/pull/9779) — Propagate mat_mul_precision() to transposed and backward convolutions

### [ScrollPrize/villa](https://github.com/ScrollPrize/villa) (Upstream contribution)
_Core Vesuvius Challenge toolkit (`vesuvius`, `vc_reader`, `volume-cartographer`)._

- `2026-12-31` **[open]** [#3246](https://github.com/ScrollPrize/villa/pull/3246) — vesuvius: chunk-group Zarr intensity sampling and use exact uint8 histogram stats (56.8-62.9x faster)

### [Hugging Face (mh0pe)](https://huggingface.co/mh0pe) (First-party models & datasets)
_Public Greek letter models and geometry/crosswalk datasets._

- `2026-12-31` **[release]** [Dataset release: vesuvius-atlas-30k-crosswalk (29,359 public canvas links across 36 specimens, MIT)](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk)
- `2026-12-31` **[release]** [Dataset release: vesuvius-megasheet-geometry (geometry-only surface atlas across 23 specimens, CC BY-NC 4.0)](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry)
- `2026-12-30` **[release]** [Model release: vesuvius-b2-greek-letter-reader-paired (damaged-crop adapters on frozen B2, CC BY-NC 4.0)](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired)
- `2026-12-23` **[release]** [Model release: vesuvius-b2-greek-letter-reader (4-fold Greek letter classifier, CC BY-NC 4.0)](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader)

### [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) (First-party repository)
_Two-trace layer-switch cutting and joining into larger tifxyz sheets._

- `2026-12-31` **[open]** [#6](https://github.com/mh0pe/cut-and-rejoin/pull/6) — feat: add unroll_skeleton, continuation, and geometry_qa pure-NumPy/SciPy packages
- `2026-12-31` **[open]** [#5](https://github.com/mh0pe/cut-and-rejoin/pull/5) — docs: upgrade README quality and add GitHub Actions CI
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/cut-and-rejoin/pull/4) — refactor: share vesuvius_spatial_core.h, delegate to vesuvius_core, add sheet_recovery_v3
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/cut-and-rejoin/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/cut-and-rejoin/pull/2) — Fix -fopenmp build docs, guard empty overlap, add multi-scroll data, runtime CSV, and charts
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/cut-and-rejoin/pull/1) — Add native neighbor lookup and fix sequential joins
- `2026-12-28` **[release]** [Public release: two-trace sheet cutter and joiner with ATLAS-30K evaluation](https://github.com/mh0pe/cut-and-rejoin)

### [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) (First-party repository)
_Blackwell B200/B300 CUDA ink-map rendering (7.2–7.7x faster at 5 depths)._

- `2026-12-31` **[open]** [#6](https://github.com/mh0pe/fast-ink-maps/pull/6) — docs,test,ci: upgrade README & ADDITIONS, 99.2% host coverage, Docker, and PantheonSim B200 CUDA CI
- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/fast-ink-maps/pull/5) — docs: update links to mh0pe/vesuvius-accelerators and ADDITIONS.md
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/fast-ink-maps/pull/4) — feat: add multi-arch A100, prefetch, multidepth, draw_opt/tile_screen, and Lean proofs (additive)
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/fast-ink-maps/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/fast-ink-maps/pull/2) — Update B200/B300 support, 7-run benchmarks, 5-cutoff parity, and draw_queue headroom check
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/fast-ink-maps/pull/1) — Support B200 and B300 and stream independent ink jobs
- `2026-12-28` **[release]** [Public release: Blackwell B200/B300 Reader V5 + V3 renderer (7.2–7.7x faster at five depths)](https://github.com/mh0pe/fast-ink-maps)

### [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) (First-party repository)
_Local sub-voxel registration moving traced sheets to rebuilt `vctomo-pag1000` scans._

- `2026-12-31` **[open]** [#6](https://github.com/mh0pe/marks-between-scans/pull/6) — feat(registration): add multi-resolution landmark, tube, FRC, and 3D field registration package
- `2026-12-31` **[open]** [#5](https://github.com/mh0pe/marks-between-scans/pull/5) — docs: upgrade README quality and add GitHub Actions CI
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/marks-between-scans/pull/4) — refactor: delegate scans and move_sheet to vesuvius_core with standalone fallbacks
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/marks-between-scans/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/marks-between-scans/pull/2) — Fix bare relative local Zarr paths, preserve mask.png, add pooled 1,047-site stats and charts
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/marks-between-scans/pull/1) — Credit HARMOS and fix local tifxyz paths
- `2026-12-28` **[release]** [Public release: local tifxyz sheet transfer across rebuilt vctomo-pag1000 scans](https://github.com/mh0pe/marks-between-scans)

### [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (First-party repository)
_Shared `vesuvius_core` package, portable C/OpenMP CT kernels, descriptor-safe segment reads, memory guard, and tile screening (formerly `verda-offload`)._

- `2026-12-31` **[open]** [#5](https://github.com/mh0pe/vesuvius-accelerators/pull/5) — feat(fields): add portable 3D field operators and fused valley-edge refinement
- `2026-12-31` **[open]** [#4](https://github.com/mh0pe/vesuvius-accelerators/pull/4) — docs,ci: fix README API/export drift, upgrade docs, and add CI workflow
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/vesuvius-accelerators/pull/3) — refactor: add shared vesuvius_core, spatial header, and promoted native kernels
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/vesuvius-accelerators/pull/2) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/vesuvius-accelerators/pull/1) — Fix nearest_hash_cpu ctypes argtypes, add tile_screen.py, benchmarks, and charts
- `2026-12-30` **[release]** [Public release: shared vesuvius_core, portable C/OpenMP CT kernels, segment reader, memory guard, and tile screening (formerly verda-offload)](https://github.com/mh0pe/vesuvius-accelerators)

### [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (First-party repository)
_Agent skill for reviewing Herculaneum ink maps and Greek hypotheses with controls._

- `2026-12-31` **[open]** [#5](https://github.com/mh0pe/vesuvius-hunt-skill/pull/5) — feat: add thin geometry & turn-triage CLI wrapper with canonical delegation
- `2026-12-31` **[open]** [#4](https://github.com/mh0pe/vesuvius-hunt-skill/pull/4) — docs: add MIT LICENSE, upgrade README, and add GitHub Actions CI
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/vesuvius-hunt-skill/pull/3) — refactor: add optional vesuvius_core.fast_search fallback and equivalence tests
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/vesuvius-hunt-skill/pull/2) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/vesuvius-hunt-skill/pull/1) — Add PhotoCraft 0.24.6 LUT kit, mesh/seam/8BIMLayr kit, fast_search.c, b2_adapters.py, and Dec 30-31 caveats
- `2026-12-30` **[release]** [Public release: Vesuvius Hunt ink-map review and Greek hypothesis skill](https://github.com/mh0pe/vesuvius-hunt-skill)

## November 2026

_No public Vesuvius contributions recorded in this month._

## October 2026

_No public Vesuvius contributions recorded in this month._
<!-- WORKLOG:END -->

## Upstream Benchmark Data & Charts

- [`data/reader_v5_uint8_normalise.csv`](data/reader_v5_uint8_normalise.csv) · [`assets/charts/reader-v5-uint8-normalise.png`](assets/charts/reader-v5-uint8-normalise.png) — exact 256-bin `uint8` histogram/LUT normalization for `DomRusso2/reader-v5`.
- [`data/villa_intensity_sampling.csv`](data/villa_intensity_sampling.csv) · [`assets/charts/villa-intensity-sampling.png`](assets/charts/villa-intensity-sampling.png) — chunk-grouped Zarr sampling & exact `uint8` histogram stats for `ScrollPrize/villa`.
- [`data/pytorch_xla_conv_precision.csv`](data/pytorch_xla_conv_precision.csv) · [`assets/charts/pytorch-xla-conv-precision.png`](assets/charts/pytorch-xla-conv-precision.png) — Cloud TPU v5e `mat_mul_precision` propagation measurements for `pytorch/xla`.
- [`data/equivalence_proofs_summary.json`](data/equivalence_proofs_summary.json) — formal equivalence proof receipts across `TurboLean`, `PastaLean`, `ClangIR`, and `zword`.

Reproduce charts with `python3 scripts/build_charts.py` and refresh the log locally with `python3 scripts/build_worklog.py`.

## Attribution & License

Code and scripts are MIT licensed ([`LICENSE`](LICENSE)). Scroll CT crops referenced by benchmarks come from the Vesuvius Challenge Open Data (CC BY-NC 4.0). No scroll CT arrays or model weights are committed in this repository.
