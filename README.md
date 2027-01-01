# Vesuvius Challenge Work Log

[![CI](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml/badge.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml)
[![Update Worklog](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/update-worklog.yml/badge.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/update-worklog.yml)
[![Coverage](assets/coverage.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg)](https://www.python.org/)

Public asset catalog, rolling 3-month contribution changelog, formal equivalence receipts, and reproducible upstream benchmark data/charts for [`mh0pe`](https://github.com/mh0pe)'s open-source [Vesuvius Challenge](https://scrollprize.org/) engineering work. Indexed hourly via GitHub Actions from [`worklog.toml`](worklog.toml) and live public GitHub and Hugging Face APIs.

## Table of Contents

- [Owned Repositories & Public Assets](#owned-repositories--public-assets)
  - [GitHub Repositories](#github-repositories)
  - [Hugging Face Models & Datasets](#hugging-face-models--datasets)
- [Rolling 3-Month Changelog](#rolling-3-month-changelog)
- [Research Preprints](#research-preprints)
- [Upstream Benchmark Data & Charts](#upstream-benchmark-data--charts)
- [Quick Start & Local Usage](#quick-start--local-usage)
- [Docker](#docker)
- [Scope & Limitations](#scope--limitations)
- [Contributing & Support](#contributing--support)
- [Attribution & License](#attribution--license)

## Owned Repositories & Public Assets

<!-- CATALOG:START -->
### GitHub Repositories

| Repository | License | Summary |
|---|---|---|
| [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) | MIT | Two-trace layer-switch cutter and joiner into larger tifxyz sheets, evaluated against ATLAS-30K. |
| [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) | MIT | Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and on-card cutter (7.2–7.7x faster at 5 depths). |
| [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) | MIT | Local sub-voxel registration transferring traced tifxyz sheets to rebuilt vctomo-pag1000 scans (0.19 vox pooled p90 across 1,047 sites). |
| [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) | MIT | Shared `vesuvius_core` package, portable C/OpenMP CT kernels, refcounted segment reader, memory guard, and Stage-2 tile screening (formerly `mh0pe/verda-offload`). |
| [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) | MIT | Agent skill for reviewing Herculaneum ink maps and testing Greek letter/word hypotheses against image and language controls. |
| [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) | MIT | Rolling 3-month public changelog, owned asset catalog, formal equivalence receipts, and upstream benchmark archive. |

### Hugging Face Models & Datasets

| Asset | Kind | License | Summary |
|---|---|---|---|
| [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) | Dataset | MIT | Crosswalk table linking Qualzz20's ATLAS-30K layouts to Forrest McDonald's 29,359 public prediction canvases across 36 specimens. |
| [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) | Dataset | CC BY-NC 4.0 | Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 3D volume coordinate mappings and support masks). |
| [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) | Model | CC BY-NC 4.0 | Frozen Dec 23, 2026 4-fold Greek letter recognition model (24 Greek letters + blank class, 4.82M params/checkpoint, ONNX/Safetensors). |
| [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) | Model | CC BY-NC 4.0 | Paired and single-view research adapters on frozen B2 features for damaged Greek letter crops (1,022 / 1,440 vs 730 / 1,440 baseline). |
<!-- CATALOG:END -->

## Rolling 3-Month Changelog

<!-- WORKLOG:START -->
_Last synced: 2027-01-01 07:08 UTC · Rolling window: November 2026 – January 2027_

## January 2027

_No public Vesuvius contributions recorded in this month._

## December 2026

### [DomRusso2/reader-v5](https://github.com/DomRusso2/reader-v5) (Upstream contribution)
_Reader V5 3D ink detection network and CLI._

- `2026-12-31` **[open]** [#4](https://github.com/DomRusso2/reader-v5/pull/4) — Exact uint8 histogram and cv2.LUT fast path for normalise() (13.8-14.5x faster, bit-identical)

### [pytorch/xla](https://github.com/pytorch/xla) (Upstream contribution)
_PyTorch/XLA compiler lowering (affects TPU transposed and backward convolutions)._

- `2026-12-31` **[open]** [#9779](https://github.com/pytorch/xla/pull/9779) — Propagate mat_mul_precision() to transposed and backward convolutions

### [ScrollPrize/villa](https://github.com/ScrollPrize/villa) (Upstream contribution)
_Core Vesuvius Challenge toolkit (`vesuvius`, `vc_reader`, `volume-cartographer`)._

- `2026-12-31` **[open]** [#3250](https://github.com/ScrollPrize/villa/pull/3250) — vesuvius: add WSM residue-aware phase unwrapping and winding/UV geometry QA
- `2026-12-31` **[open]** [#3249](https://github.com/ScrollPrize/villa/pull/3249) — vesuvius: load WSM checkpoints with weights_only=True and mmap=True (3.68x lower peak RAM)
- `2026-12-31` **[open]** [#3246](https://github.com/ScrollPrize/villa/pull/3246) — vesuvius: chunk-group Zarr intensity sampling and use exact uint8 histogram stats

### [Hugging Face (mh0pe)](https://huggingface.co/mh0pe) (First-party models & datasets)
_Public Greek letter models and geometry/crosswalk datasets._

- `2026-12-31` **[release]** [Dataset release: vesuvius-atlas-30k-crosswalk (29,359 public canvas links across 36 specimens, MIT)](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk)
- `2026-12-31` **[release]** [Dataset release: vesuvius-megasheet-geometry (geometry-only surface atlas across 23 specimens, CC BY-NC 4.0)](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry)
- `2026-12-30` **[release]** [Model release: vesuvius-b2-greek-letter-reader-paired (damaged-crop adapters on frozen B2, CC BY-NC 4.0)](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired)
- `2026-12-23` **[release]** [Model release: vesuvius-b2-greek-letter-reader (4-fold Greek letter classifier, CC BY-NC 4.0)](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader)

### [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) (First-party repository)
_Two-trace layer-switch cutting and joining into larger tifxyz sheets._

- `2026-12-31` **[merged]** [#7](https://github.com/mh0pe/cut-and-rejoin/pull/7) — feat: add pure-NumPy/SciPy turn_placement and sheet_identity solvers
- `2026-12-31` **[merged]** [#6](https://github.com/mh0pe/cut-and-rejoin/pull/6) — feat: add unroll_skeleton, continuation, and geometry_qa pure-NumPy/SciPy packages
- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/cut-and-rejoin/pull/5) — docs: upgrade README quality and add GitHub Actions CI
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/cut-and-rejoin/pull/4) — refactor: share vesuvius_spatial_core.h, delegate to vesuvius_core, add sheet_recovery_v3
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/cut-and-rejoin/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/cut-and-rejoin/pull/2) — Fix -fopenmp build docs, guard empty overlap, add multi-scroll data, runtime CSV, and charts
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/cut-and-rejoin/pull/1) — Add native neighbor lookup and fix sequential joins
- `2026-12-28` **[release]** [Public release: two-trace sheet cutter and joiner with ATLAS-30K evaluation](https://github.com/mh0pe/cut-and-rejoin)

### [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) (First-party repository)
_Blackwell B200/B300 CUDA ink-map rendering (7.2–7.7x faster at 5 depths)._

- `2026-12-31` **[merged]** [#6](https://github.com/mh0pe/fast-ink-maps/pull/6) — docs,test,ci: upgrade README & ADDITIONS, 99.2% host coverage, Docker, and PantheonSim B200 CUDA CI
- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/fast-ink-maps/pull/5) — docs: update links to mh0pe/vesuvius-accelerators and ADDITIONS.md
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/fast-ink-maps/pull/4) — feat: add multi-arch A100, prefetch, multidepth, draw_opt/tile_screen, and Lean proofs (additive)
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/fast-ink-maps/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/fast-ink-maps/pull/2) — Update B200/B300 support, 7-run benchmarks, 5-cutoff parity, and draw_queue headroom check
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/fast-ink-maps/pull/1) — Support B200 and B300 and stream independent ink jobs
- `2026-12-28` **[release]** [Public release: Blackwell B200/B300 Reader V5 + V3 renderer (7.2–7.7x faster at five depths)](https://github.com/mh0pe/fast-ink-maps)

### [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) (First-party repository)
_Local sub-voxel registration moving traced sheets to rebuilt `vctomo-pag1000` scans._

- `2026-12-31` **[merged]** [#6](https://github.com/mh0pe/marks-between-scans/pull/6) — feat(registration): add multi-resolution landmark, tube, FRC, and 3D field registration package
- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/marks-between-scans/pull/5) — docs: upgrade README quality and add GitHub Actions CI
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/marks-between-scans/pull/4) — refactor: delegate scans and move_sheet to vesuvius_core with standalone fallbacks
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/marks-between-scans/pull/3) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/marks-between-scans/pull/2) — Fix bare relative local Zarr paths, preserve mask.png, add pooled 1,047-site stats and charts
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/marks-between-scans/pull/1) — Credit HARMOS and fix local tifxyz paths
- `2026-12-28` **[release]** [Public release: local tifxyz sheet transfer across rebuilt vctomo-pag1000 scans](https://github.com/mh0pe/marks-between-scans)

### [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (First-party repository)
_Shared `vesuvius_core` package, portable C/OpenMP CT kernels, descriptor-safe segment reads, memory guard, and tile screening (formerly `verda-offload`)._

- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/vesuvius-accelerators/pull/5) — feat(fields): add portable 3D field operators and fused valley-edge refinement
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/vesuvius-accelerators/pull/4) — docs,ci: fix README API/export drift, upgrade docs, and add CI workflow
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/vesuvius-accelerators/pull/3) — refactor: add shared vesuvius_core, spatial header, and promoted native kernels
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/vesuvius-accelerators/pull/2) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/vesuvius-accelerators/pull/1) — Fix nearest_hash_cpu ctypes argtypes, add tile_screen.py, benchmarks, and charts
- `2026-12-30` **[release]** [Public release: shared vesuvius_core, portable C/OpenMP CT kernels, segment reader, memory guard, and tile screening (formerly verda-offload)](https://github.com/mh0pe/vesuvius-accelerators)

### [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (First-party repository)
_Agent skill for reviewing Herculaneum ink maps and Greek hypotheses with controls._

- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/vesuvius-hunt-skill/pull/5) — feat: add thin geometry & turn-triage CLI wrapper with canonical delegation
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/vesuvius-hunt-skill/pull/4) — docs: add MIT LICENSE, upgrade README, and add GitHub Actions CI
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/vesuvius-hunt-skill/pull/3) — refactor: add optional vesuvius_core.fast_search fallback and equivalence tests
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/vesuvius-hunt-skill/pull/2) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/vesuvius-hunt-skill/pull/1) — Add PhotoCraft 0.24.6 LUT kit, mesh/seam/8BIMLayr kit, fast_search.c, b2_adapters.py, and Dec 30-31 caveats
- `2026-12-30` **[release]** [Public release: Vesuvius Hunt ink-map review and Greek hypothesis skill](https://github.com/mh0pe/vesuvius-hunt-skill)

## November 2026

_No public Vesuvius contributions recorded in this month._
<!-- WORKLOG:END -->

## Research Preprints

Six public research preprints (no `PHerc. Paris 4` analysis, no `PHerc. 1447` measurements, no unapproved candidate readings, **not peer reviewed**) are indexed in [`papers/README.md`](papers/README.md):

- [Paper 02 — Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans](papers/02-negative-controls-cross-resolution-ink.md) *(backs [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill))*
- [Paper 04 — Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri](papers/04-simulated-stroke-and-photo-supervision-transfer.md) *(backs [`vesuvius-b2-greek-letter-reader`](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) & [`vesuvius-b2-greek-letter-reader-paired`](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired))*
- [Paper 06 — Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography](papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) *(backs [`vesuvius-megasheet-geometry`](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) & [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators))*
- [Paper 13 — Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators](papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) *(backs [`fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps) & [`DomRusso2/reader-v5#4`](https://github.com/DomRusso2/reader-v5/pull/4))*
- [Paper 14 — Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches](papers/14-non-uniqueness-in-exact-turn-assignments.md) *(backs [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin))*
- [Paper 19 — Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage](papers/19-papyrus-surface-area-census-34-scans.md) *(backs [`vesuvius-megasheet-geometry`](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) & [`vesuvius-atlas-30k-crosswalk`](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk); `PHerc. Paris 4` subsection removed pending clearance)*

## Upstream Benchmark Data & Charts

- [`data/reader_v5_uint8_normalise.csv`](data/reader_v5_uint8_normalise.csv) · [`assets/charts/reader-v5-uint8-normalise.png`](assets/charts/reader-v5-uint8-normalise.png) — exact 256-bin `uint8` histogram/LUT normalization for `DomRusso2/reader-v5` ([#4](https://github.com/DomRusso2/reader-v5/pull/4)).
- [`data/villa_intensity_sampling.csv`](data/villa_intensity_sampling.csv) · [`assets/charts/villa-intensity-sampling.png`](assets/charts/villa-intensity-sampling.png) — chunk-grouped Zarr sampling & exact `uint8` histogram stats for `ScrollPrize/villa` ([#3246](https://github.com/ScrollPrize/villa/pull/3246)); updated at commit `664678b` to preserve exact `(z, y, x)` proposal order on foreground and sparse-label paths (value-for-value match across 9 runs on `384³` crops of `PHerc0139`, `PHerc0814`, `PHerc1203`; CSV/chart above predate `664678b` and should be re-timed if citing throughput).
- `ScrollPrize/villa` ([#3249](https://github.com/ScrollPrize/villa/pull/3249)) — WSM checkpoint loading with `weights_only=True, mmap=True` (`3.65×` faster load, `3.68×` lower `VmHWM` on the 2.57 GB DINOvol checkpoint, `0.0` diff on `PHerc0814`/`PHerc1203`/`PHerc0139`; benchmark table in PR description).
- `ScrollPrize/villa` ([#3250](https://github.com/ScrollPrize/villa/pull/3250)) — WSM Goldstein branch-cut residue-aware phase unwrapping & winding/UV geometry QA (`100.00%` coverage, `384³` scroll benchmark in PR description).
- [`data/pytorch_xla_conv_precision.csv`](data/pytorch_xla_conv_precision.csv) · [`assets/charts/pytorch-xla-conv-precision.png`](assets/charts/pytorch-xla-conv-precision.png) — Cloud TPU v5e `mat_mul_precision` propagation measurements for `pytorch/xla` ([#9779](https://github.com/pytorch/xla/pull/9779)).
- [`data/equivalence_proofs_summary.json`](data/equivalence_proofs_summary.json) — formal equivalence proof receipts across `TurboLean`, `PastaLean`, `ClangIR`, and `zword` (7/7 proof suites passing).

## Quick Start & Local Usage

### Prerequisites

- **Python 3.12+** (stdlib-only `tomllib`, `urllib.request`, and `unittest` for [`scripts/build_worklog.py`](scripts/build_worklog.py) and unit tests).
- **Optional (charts only):** [`Pillow`](https://python-pillow.org/) and DejaVu Sans TrueType fonts (`fonts-dejavu-core` on Debian/Ubuntu) for [`scripts/build_charts.py`](scripts/build_charts.py).
- **Optional (higher GitHub API rate limit):** set `GITHUB_TOKEN` or `GH_TOKEN` in the environment when running `scripts/build_worklog.py`.

### Clone & Run Unit Tests

```bash
git clone https://github.com/mh0pe/vesuvius-worklog.git
cd vesuvius-worklog
python3 -m unittest discover -s tests -v
```

Expected output:

```text
test_fetch_public_assets_discovers_public_and_excludes_private (test_build_worklog.BuildWorklogTests.test_fetch_public_assets_discovers_public_and_excludes_private) ... ok
test_filter_excludes_non_vesuvius_and_self_prs (test_build_worklog.BuildWorklogTests.test_filter_excludes_non_vesuvius_and_self_prs) ... ok
test_render_groups_by_month_and_project_with_empty_months_and_custom_url (test_build_worklog.BuildWorklogTests.test_render_groups_by_month_and_project_with_empty_months_and_custom_url) ... ok
test_repo_aliases_deduplicates_renamed_repo_prs (test_build_worklog.BuildWorklogTests.test_repo_aliases_deduplicates_renamed_repo_prs) ... ok
test_rolling_months_year_boundary (test_build_worklog.BuildWorklogTests.test_rolling_months_year_boundary) ... ok
test_update_readme_is_idempotent (test_build_worklog.BuildWorklogTests.test_update_readme_is_idempotent) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.006s

OK
```

### Refresh Worklog & Rebuild Benchmark Charts

```bash
# Sync owned asset catalog and rolling 3-month changelog into README.md
python3 scripts/build_worklog.py

# Render deterministic PNG charts from data/*.csv (requires Pillow + DejaVu Sans)
python3 scripts/build_charts.py
```

Expected output:

```text
assets=10 fetched=134 changed=True
wrote /path/to/vesuvius-worklog/assets/charts/reader-v5-uint8-normalise.png (50,858 bytes)
wrote /path/to/vesuvius-worklog/assets/charts/villa-intensity-sampling.png (51,524 bytes)
wrote /path/to/vesuvius-worklog/assets/charts/pytorch-xla-conv-precision.png (64,307 bytes)
```

### Configuration (`worklog.toml`)

[`worklog.toml`](worklog.toml) controls public repository discovery, filtering, canonical naming, and curated milestones:

```toml
author = "mh0pe"
hf_author = "mh0pe"
window_months = 3

tracked_repos = ["mh0pe/fast-ink-maps", "ScrollPrize/villa"]
exclude_repos = ["mh0pe/vesuvius-worklog", "Klipper3d/klipper"]
keywords = ["vesuvius-worklog", "vesuvius", "scrollprize", "pherc", "tifxyz", "herculaneum"]

[repo_aliases]
"mh0pe/verda-offload" = "mh0pe/vesuvius-accelerators"
```

- `tracked_repos` — First-party and upstream `owner/repo` slugs always queried via the GitHub Pulls API and retained in the changelog.
- `exclude_repos` — Repositories omitted from catalog discovery and PR indexing (such as self-sync PRs on `mh0pe/vesuvius-worklog` and unrelated projects).
- `keywords` — Case-insensitive substrings matched against PR titles/bodies and repository descriptions to capture Vesuvius work outside `tracked_repos`.
- `repo_aliases` — Canonical mapping for renamed repositories so historical and current PR URLs deduplicate under one project heading.
- `[[assets]]` — Curated owned GitHub repositories (`kind = "github"`) and Hugging Face releases (`kind = "hf-model"`, `"hf-dataset"`, `"hf-space"`), merged with live public API discovery.
- `[[manual_entries]]` — Dated standalone release entries merged into the monthly changelog alongside `[projects."owner/repo"]` role and summary metadata.

## Docker

Build and run the self-contained Python 3.12 test image locally using [`Dockerfile`](Dockerfile):

```bash
docker build -t vesuvius-worklog:ci .
docker run --rm vesuvius-worklog:ci
```

## Scope & Limitations

**When not to use this:**

- **Rolling 3-month window only:** The rendered changelog covers only the current UTC month plus the previous two calendar months (`window_months = 3`). Older public contributions roll out of `README.md` automatically; inspect target repositories or git history for full archives.
- **Public GitHub PRs and Hugging Face assets only:** This repository indexes public pull requests, public non-fork GitHub repositories, and public Hugging Face models/datasets/Spaces—not private experiment history, internal research ledgers, or unpublished trials.
- **Auto-synced `README.md` commits are not scientific validation:** Hourly workflow commits record public PR status (`[open]`, `[merged]`, `[release]`) and asset metadata; they do not establish papyrological readings or scientific pass/fail evidence. Refer to [`data/equivalence_proofs_summary.json`](data/equivalence_proofs_summary.json) and each linked repository for formal equivalence proofs, benchmarks, and controls.
- **Not a runtime CT package:** Install [`mh0pe/vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators), [`mh0pe/fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps), [`mh0pe/cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin), [`mh0pe/marks-between-scans`](https://github.com/mh0pe/marks-between-scans), or [`mh0pe/vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill) directly for scroll processing tools.

## Contributing & Support

- **Contribution guidelines:** See [`CONTRIBUTING.md`](CONTRIBUTING.md) for test, `>= 95%` coverage, Docker verification, and `worklog.toml` sync rules.
- **Issues & bug reports:** Open an issue on the [GitHub issue tracker](https://github.com/mh0pe/vesuvius-worklog/issues) for broken links, indexing edge cases, or chart reproduction questions.
- **Synthetic-only test & data hygiene:** Unit tests in [`tests/`](tests/test_build_worklog.py) must use deterministic synthetic fixtures and mocked HTTP responses (`unittest.mock`) with zero live network calls. Never include private experiment records, credentials, unpublished papyrus readings, sealed scroll coordinates, raw CT volume arrays, or model weights in issues or pull requests.
- **Marker preservation:** Keep the HTML catalog and worklog sync comment markers in `README.md` intact; edit [`worklog.toml`](worklog.toml) rather than hand-editing generated blocks.

## Attribution & License

Code and scripts are MIT licensed ([`LICENSE`](LICENSE)). Scroll CT crops referenced by upstream benchmarks come from [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**), and linked Hugging Face releases carry the per-asset licenses (`MIT` or `CC BY-NC 4.0`) listed in the catalog above. No scroll CT arrays or model weights are committed in this repository.
