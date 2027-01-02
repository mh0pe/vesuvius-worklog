# Vesuvius Challenge Work Log

*Part of my **Vesuvius Challenge** open-source portfolio: [**vesuvius-worklog**](https://github.com/mh0pe/vesuvius-worklog) · [fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) · [vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) · [vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) · [marks-between-scans](https://github.com/mh0pe/marks-between-scans) · [cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) · [faster-herculex](https://github.com/mh0pe/faster-herculex) · [awesome-project-vesuvius](https://github.com/mh0pe/awesome-project-vesuvius) · [Research Preprints](https://github.com/mh0pe/vesuvius-worklog/tree/main/papers)*

[![CI](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml/badge.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml)
[![Update Worklog](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/update-worklog.yml/badge.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/update-worklog.yml)
[![Coverage](assets/coverage.svg)](https://github.com/mh0pe/vesuvius-worklog/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg)](https://www.python.org/)

> **Research Preprints (18 manuscripts — Markdown, LaTeX & PDF):** Browse the full index in [`papers/README.md`](papers/README.md) ([Markdown](papers/) · [LaTeX](papers/latex/) · [PDF](papers/pdf/)) or jump to [#research-preprints](#research-preprints) below, starting with [Paper 00 — Reassessment of 1,109 methods set aside](papers/00-reassessment-of-methods-set-aside.md) ([PDF](papers/pdf/00-reassessment-of-methods-set-aside.pdf) · [TeX](papers/latex/00-reassessment-of-methods-set-aside.tex)).

Central hub for [`mh0pe`](https://github.com/mh0pe)'s open-source [Vesuvius Challenge](https://scrollprize.org/) engineering and research portfolio: **8 MIT-licensed GitHub repositories**, **5 Hugging Face models & datasets**, **6 upstream pull requests**, **18 publication-cleared research preprints** (Markdown, LaTeX, and PDF), formal equivalence proof receipts, and reproducible benchmark CSVs/charts. The catalog and rolling 3-month changelog sync hourly via GitHub Actions from [`worklog.toml`](worklog.toml) and public GitHub and Hugging Face APIs.

## Ecosystem Architecture

```mermaid
flowchart LR
    subgraph DATA["Open Data & Community Foundations"]
        VC["Vesuvius Open Data (CC BY-NC 4.0)"]
        ATLAS["Qualzz20 ATLAS-30K (MIT)"]
        FORREST["Forrest McDonald Canvases (29,359)"]
        HERC["HerculeX & Reader V3/V5"]
    end

    subgraph REPOS["7 First-Party GitHub Repos (MIT)"]
        WL["vesuvius-worklog (Hub & Proofs)"]
        ACC["vesuvius-accelerators (vesuvius_core)"]
        FIM["fast-ink-maps (B200/B300 CUDA)"]
        CAR["cut-and-rejoin (Sheet & Turn QA)"]
        MBS["marks-between-scans (Registration)"]
        HUNT["vesuvius-hunt-skill (Review & 3D)"]
        FHX["faster-herculex (1.7-2.3x CPU Trace)"]
    end

    subgraph HF["5 Hugging Face Releases"]
        MGS["megasheet-geometry (23 Specimens)"]
        CW["atlas-30k-crosswalk (36 Specimens)"]
        B2["b2-greek-letter-reader (4-Fold B2)"]
        B2P["b2-greek-letter-reader-paired (Adapters)"]
        B2F["b2-greek-letter-reader-finetuned (Rolled Scrolls)"]
    end

    subgraph UP["6 Upstream Pull Requests"]
        V3246["ScrollPrize/villa #3246 (Zarr Stats)"]
        V3249["ScrollPrize/villa #3249 (WSM mmap)"]
        V3250["ScrollPrize/villa #3250 (WSM QA)"]
        R5PR["DomRusso2/reader-v5 #4 (uint8 LUT)"]
        XLAPR["pytorch/xla #9779 (Conv Precision)"]
        HXPR["adambetka2/herculex #21 (Fast Trace)"]
    end

    subgraph PAPERS["18 Research Preprints (MD · TeX · PDF)"]
        P00["Paper 00 (946/1,109 Set-Aside Audit)"]
        P01["Paper 01 (Cut & Rejoin Eval)"]
        P02["Paper 02 (Negative Controls)"]
        P04["Paper 04 (Stroke Transfer)"]
        P05["Paper 05 (Correlated Wrong Turns)"]
        P06["Paper 06 (Written Face)"]
        P07["Paper 07 (Executable Protocols)"]
        P08["Paper 08 (Retrace Repeatability)"]
        P09["Paper 09 (Mirror Asymmetry)"]
        P11["Paper 11 (Ink vs Fibre Signs)"]
        P13["Paper 13 (Reproducibility)"]
        P14["Paper 14 (Turn Ties)"]
        P16["Paper 16 (Blinded VLM Judges)"]
        P18["Paper 18 (Surface Score)"]
        P19["Paper 19 (34-Scan Census)"]
        P20["Paper 20 (TPU Conv Precision)"]
        P21["Paper 21 (Scan Registration)"]
        P22["Paper 22 (Formal Proofs & Speed)"]
    end

    VC --> ACC
    VC --> FIM
    VC --> MBS
    ATLAS --> CAR
    ATLAS --> CW
    FORREST --> CW
    HERC --> CAR
    HERC --> FIM
    HERC --> FHX

    ACC --> CAR
    ACC --> MBS
    ACC --> HUNT
    ACC --> FIM

    MGS --> P06
    MGS --> P19
    CW --> P19
    B2 --> B2P
    B2 --> B2F
    B2 --> P04
    B2P --> P04
    B2 --> P08

    FIM --> R5PR
    FIM --> XLAPR
    FIM --> P13
    FHX --> HXPR
    ACC --> V3246
    ACC --> V3249
    ACC --> V3250
    CAR --> P01
    CAR --> P05
    CAR --> P14
    CAR --> P18
    XLAPR --> P20
    MBS --> P21
    HUNT --> P02
    HUNT --> P07
    HUNT --> P09
    HUNT --> P11
    HUNT --> P16
    WL --> P00
    WL --> P22
    SYNC["Hourly Actions Sync (worklog.toml)"] -.->|"Updates"| WL
    WL -.->|"Indexes"| HF
    WL -.->|"Tracks"| UP
```

## Table of Contents

- [Ecosystem Architecture](#ecosystem-architecture)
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
| [mh0pe/awesome-project-vesuvius](https://github.com/mh0pe/awesome-project-vesuvius) | MIT | Curated Awesome list and machine-validated JSON catalog (243 public resources, 59 official `📜`, across 12 categories), sorted by last release date, last merge date, window-bounded average PR stale days (7/30/90/365d), and GitHub stars, with automated daily curation from official `ScrollPrize`, `educelab`, Hugging Face `scrollprize`, and `ScrollPrize/villa` `20_community_projects.md` accounts. |
| [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) | MIT | Two-trace layer-switch cutter and joiner into larger tifxyz sheets, evaluated against ATLAS-30K. |
| [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) | MIT | Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and on-card cutter (7.2–7.7x faster at 5 depths). |
| [mh0pe/faster-herculex](https://github.com/mh0pe/faster-herculex) | MIT / CC BY-NC 4.0 (sample puzzles/pictures) | 1.7–2.3x faster byte-identical CPU sheet tracing and 6.0x faster incremental min-cut turn-number solver for HerculeX (10,000+ SHA-256 verified files). |
| [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) | MIT | Local sub-voxel registration transferring traced tifxyz sheets to rebuilt vctomo-pag1000 scans (0.19 vox pooled p90 across 1,047 sites). |
| [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) | MIT | Shared `vesuvius_core` package, portable C/OpenMP CT kernels, refcounted segment reader, memory guard, and Stage-2 tile screening. |
| [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) | MIT | Agent skill for reviewing Herculaneum ink maps, log-odds evidence fusion, layered 3D export, and testing Greek letter/word hypotheses against image and language controls. |
| [mh0pe/vesuvius-lean-proofs](https://github.com/mh0pe/vesuvius-lean-proofs) | — | Zero-sorry Lean 4 formal equivalence, fixed-point trilerp_q8 word-refinement, discrete byte-valley optimization, and Zarr chunk-slicing proofs for Vesuvius Challenge pipelines |
| [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) | MIT | Rolling 3-month public changelog, owned asset catalog, 18 research preprints, formal equivalence receipts, and upstream benchmark archive. |

### Hugging Face Models & Datasets

| Asset | Kind | License | Summary |
|---|---|---|---|
| [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) | Dataset | MIT | Crosswalk table linking Qualzz20's ATLAS-30K layouts to Forrest McDonald's 29,359 public prediction canvases across 36 specimens. |
| [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) | Dataset | CC BY-NC 4.0 | Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 3D volume coordinate mappings and support masks). |
| [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) | Model | CC BY-NC 4.0 | Frozen Dec 23, 2026 4-fold Greek letter recognition model (24 Greek letters + blank class, 4.82M params/checkpoint, ONNX/Safetensors). |
| [mh0pe/vesuvius-b2-greek-letter-reader-finetuned](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-finetuned) | Model | CC BY-NC 4.0 | B2 taught further on 2,575 letters of rolled scrolls and on blank papyrus: a letter share of .5 or more on 2% of blank backs (original 62%), first name right on 89% of 1,076 letters of left-out scrolls (original 81%). |
| [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) | Model | CC BY-NC 4.0 | Paired and single-view research adapters on frozen B2 features for damaged Greek letter crops (1,022 / 1,440 vs 730 / 1,440 baseline). |
<!-- CATALOG:END -->

## Rolling 3-Month Changelog

<!-- WORKLOG:START -->
_Last synced: 2027-01-02 12:10 UTC · Rolling window: November 2026 – January 2027_

## January 2027

### [adambetka2/herculex](https://github.com/adambetka2/herculex) (Upstream contribution)
_3D papyrus sheet tracer (`unroll-trace`) and min-cut turn-number solver._

- `2027-01-01` **[open]** [#25](https://github.com/adambetka2/herculex/pull/25) — unroll-trace: add --unit-um for predictions finer than 9 µm
- `2027-01-01` **[open]** [#23](https://github.com/adambetka2/herculex/pull/23) — save-graph: emit pre-merge surfel_patch.bin and certified Picard-Queyranne open_turns.bin
- `2027-01-01` **[open]** [#22](https://github.com/adambetka2/herculex/pull/22) — Load WSM checkpoints with weights_only=True and mmap=True
- `2027-01-01` **[open]** [#21](https://github.com/adambetka2/herculex/pull/21) — perf(unroll): 1.7-2.3x faster byte-identical CPU tracing and incremental kept-flow turn cuts

### [DomRusso2/reader-v5](https://github.com/DomRusso2/reader-v5) (Upstream contribution)
_Reader V5 3D ink detection network and CLI._

- `2027-01-01` **[open]** [#7](https://github.com/DomRusso2/reader-v5/pull/7) — Add --shifts single-fetch multi-depth slab reuse for read-sv and read-tifxyz
- `2027-01-01` **[open]** [#6](https://github.com/DomRusso2/reader-v5/pull/6) — Support mask.png meshes and optional vc-delta3d (.vcd3d.zarr) scans
- `2027-01-01` **[open]** [#5](https://github.com/DomRusso2/reader-v5/pull/5) — fix(network): sum the branch logits in fp32

### [pytorch/xla](https://github.com/pytorch/xla) (Upstream contribution)
_PyTorch/XLA compiler lowering (affects TPU transposed and backward convolutions)._

- `2027-01-01` **[open]** [#9782](https://github.com/pytorch/xla/pull/9782) — Lower float32 sigmoid to 1 / (1 + exp(-x))

### [ScrollPrize/villa](https://github.com/ScrollPrize/villa) (Upstream contribution)
_Core Vesuvius Challenge toolkit (`vesuvius`, `vc_reader`, `volume-cartographer`)._

- `2027-01-01` **[open]** [#3272](https://github.com/ScrollPrize/villa/pull/3272) — vc_obj2tifxyz: keep the rim of a sheet that comes back from OBJ
- `2027-01-01` **[open]** [#3271](https://github.com/ScrollPrize/villa/pull/3271) — spiral-fitting: drop a leftover mask.tif when writing a tifxyz surface
- `2027-01-01` **[open]** [#3270](https://github.com/ScrollPrize/villa/pull/3270) — ink inference: no more black patch edges with --overlap 0
- `2027-01-01` **[open]** [#3265](https://github.com/ScrollPrize/villa/pull/3265) — voi: add optional union-dilution and GT-support merge diagnostics
- `2027-01-01` **[open]** [#3264](https://github.com/ScrollPrize/villa/pull/3264) — vesuvius: load nnU-Net checkpoints without running pickled code
- `2027-01-01` **[open]** [#3263](https://github.com/ScrollPrize/villa/pull/3263) — dinovol: load pretrained checkpoints without running pickled code
- `2027-01-01` **[open]** [#3262](https://github.com/ScrollPrize/villa/pull/3262) — ink-detection: load optimized_inference checkpoints without running pickled code
- `2027-01-01` **[open]** [#3261](https://github.com/ScrollPrize/villa/pull/3261) — ink_detection: open Zarr volumes on hosts that cannot list them
- `2027-01-01` **[open]** [#3260](https://github.com/ScrollPrize/villa/pull/3260) — docs(community): fix broken/archived links and add mh0pe MIT tools and 18 preprints

### [AndreasHad04/vctomo-align](https://github.com/AndreasHad04/vctomo-align)

- `2027-01-01` **[open]** [#4](https://github.com/AndreasHad04/vctomo-align/pull/4) — occupancy: read only the middle of a cube, the rest isn't looked at
- `2027-01-01` **[merged]** [#3](https://github.com/AndreasHad04/vctomo-align/pull/3) — occupancy: a piece of the scan that can't be read is an error, not empty papyrus
- `2027-01-01` **[merged]** [#2](https://github.com/AndreasHad04/vctomo-align/pull/2) — feat: add opt-in CT occupancy guard (--mask-empty-ct) and local 72^3 block-shift check

### [aviad12g/tifxyz-doctor](https://github.com/aviad12g/tifxyz-doctor)

- `2027-01-01` **[closed]** [#5](https://github.com/aviad12g/tifxyz-doctor/pull/5) — Add exact UV injectivity audit, mask.png contract, and Adobe 8BIMLayr tag 37724 checks

### [Hugging Face (mh0pe)](https://huggingface.co/mh0pe) (First-party models & datasets)
_Public Greek letter models and geometry/crosswalk datasets._

- `2027-01-01` **[release]** [Model release: vesuvius-b2-greek-letter-reader-finetuned (B2 on letters of rolled scrolls, blank backs called a letter 62% -> 2%, CC BY-NC 4.0)](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-finetuned)

### [mh0pe/awesome-project-vesuvius](https://github.com/mh0pe/awesome-project-vesuvius) (First-party repository)
_Curated ecosystem directory and machine-validated JSON resource catalog (243 public resources, 59 official `📜`, across 12 categories) with automated daily curation and release/merge/PR-staleness/star ranking._

- `2027-01-01` **[release]** [Public release: curated Project Vesuvius ecosystem list and machine-validated JSON catalog (243 public resources, 59 official 📜, across 12 categories)](https://github.com/mh0pe/awesome-project-vesuvius)

### [mh0pe/faster-herculex](https://github.com/mh0pe/faster-herculex) (First-party repository)
_1.7–2.3x faster byte-identical CPU `unroll-trace` and incremental min-cut turn-number solver patch/benchmark suite for HerculeX._

- `2027-01-01` **[release]** [Public release: 1.7–2.3x faster byte-identical CPU sheet tracing and 6.0x faster turn solver for HerculeX](https://github.com/mh0pe/faster-herculex)

### [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) (First-party repository)
_Local sub-voxel registration moving traced sheets to rebuilt `vctomo-pag1000` scans._

- `2027-01-01` **[merged]** [#7](https://github.com/mh0pe/marks-between-scans/pull/7) — fix: count places that are empty on the old scan apart from the new one

### [Nicodol/spiralcheck](https://github.com/Nicodol/spiralcheck)

- `2027-01-01` **[closed]** [#1](https://github.com/Nicodol/spiralcheck/pull/1) — Add 64^3 Zarr chunk-parentage leakage audit and paired BCPA metric

### [ScrollPrize/vc-delta3d](https://github.com/ScrollPrize/vc-delta3d)

- `2027-01-01` **[open]** [#31](https://github.com/ScrollPrize/vc-delta3d/pull/31) — recompress_zarr: preflight levels and reject duplicates before opening output

## December 2026

### [DomRusso2/reader-v5](https://github.com/DomRusso2/reader-v5) (Upstream contribution)
_Reader V5 3D ink detection network and CLI._

- `2026-12-31` **[open]** [#4](https://github.com/DomRusso2/reader-v5/pull/4) — Exact uint8 histogram and cv2.LUT fast path for normalise() (13.8-14.5x faster, bit-identical)

### [pytorch/xla](https://github.com/pytorch/xla) (Upstream contribution)
_PyTorch/XLA compiler lowering (affects TPU transposed and backward convolutions)._

- `2026-12-31` **[open]** [#9779](https://github.com/pytorch/xla/pull/9779) — Propagate mat_mul_precision() to transposed and backward convolutions

### [ScrollPrize/villa](https://github.com/ScrollPrize/villa) (Upstream contribution)
_Core Vesuvius Challenge toolkit (`vesuvius`, `vc_reader`, `volume-cartographer`)._

- `2026-12-31` **[closed]** [#3250](https://github.com/ScrollPrize/villa/pull/3250) — vesuvius: add WSM residue-aware phase unwrapping and winding/UV geometry QA
- `2026-12-31` **[open]** [#3249](https://github.com/ScrollPrize/villa/pull/3249) — vesuvius: load WSM checkpoints without running pickled code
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
_Shared `vesuvius_core` package, portable C/OpenMP CT kernels, descriptor-safe segment reads, memory guard, and tile screening._

- `2026-12-31` **[merged]** [#5](https://github.com/mh0pe/vesuvius-accelerators/pull/5) — feat(fields): add portable 3D field operators and fused valley-edge refinement
- `2026-12-31` **[merged]** [#4](https://github.com/mh0pe/vesuvius-accelerators/pull/4) — docs,ci: fix README API/export drift, upgrade docs, and add CI workflow
- `2026-12-31` **[merged]** [#3](https://github.com/mh0pe/vesuvius-accelerators/pull/3) — refactor: add shared vesuvius_core, spatial header, and promoted native kernels
- `2026-12-31` **[merged]** [#2](https://github.com/mh0pe/vesuvius-accelerators/pull/2) — Add Vesuvius Challenge work log link to README
- `2026-12-31` **[merged]** [#1](https://github.com/mh0pe/vesuvius-accelerators/pull/1) — Fix nearest_hash_cpu ctypes argtypes, add tile_screen.py, benchmarks, and charts
- `2026-12-30` **[release]** [Public release: shared vesuvius_core, portable C/OpenMP CT kernels, segment reader, memory guard, and tile screening](https://github.com/mh0pe/vesuvius-accelerators)

### [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (First-party repository)
_Agent skill for reviewing Herculaneum ink maps, log-odds fusion, layered 3D export, and Greek hypotheses with controls._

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

Eighteen publication-cleared research preprints (no embargoed specimen analysis, no sealed-specimen measurements, no unapproved candidate readings, **not peer reviewed**, **Markdown + LaTeX + PDF**) are indexed in [`papers/README.md`](papers/README.md):

| Paper | Title | Formats | Key Finding | Companion Public Assets |
| ---: | --- | --- | --- | --- |
| 00 | [Reassessment of 1,109 methods set aside in a program for virtual unrolling and ink detection](papers/00-reassessment-of-methods-set-aside.md) | [MD](papers/00-reassessment-of-methods-set-aside.md) · [TeX](papers/latex/00-reassessment-of-methods-set-aside.tex) · [PDF](papers/pdf/00-reassessment-of-methods-set-aside.pdf) | Audits 1,109 dismissals (`946` cleared entries reported; `163` touching an embargoed specimen omitted pending clearance through 25 June 2027). Across the full register, only `97/540` tested failures carry strong negative evidence, and `94` were reversed in whole or in part. | All 7 `mh0pe` repos & 5 HF releases |
| 01 | [Sheet-switch frequency and surface size after cutting and rejoining traces of carbonized papyrus](papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md) | [MD](papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md) · [TeX](papers/latex/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.tex) · [PDF](papers/pdf/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.pdf) | Switches fell from `0.566–1.324` to `0.306–0.415` per 100 steps (`PHerc. 1299` and `1451` met both marks; `1545` missed size ratio `1.41`; `332` missed both). Embargoed local-follower subsection omitted. | [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin), [`faster-herculex`](https://github.com/mh0pe/faster-herculex) |
| 02 | [Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans](papers/02-negative-controls-cross-resolution-ink.md) | [MD](papers/02-negative-controls-cross-resolution-ink.md) · [TeX](papers/latex/02-negative-controls-cross-resolution-ink.tex) · [PDF](papers/pdf/02-negative-controls-cross-resolution-ink.pdf) | Measures false confirmation when re-checking coarse ink candidates on sharper scans against blank-back and random controls. | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill), [`marks-between-scans`](https://github.com/mh0pe/marks-between-scans) |
| 04 | [Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri](papers/04-simulated-stroke-and-photo-supervision-transfer.md) | [MD](papers/04-simulated-stroke-and-photo-supervision-transfer.md) · [TeX](papers/latex/04-simulated-stroke-and-photo-supervision-transfer.tex) · [PDF](papers/pdf/04-simulated-stroke-and-photo-supervision-transfer.pdf) | 24 matched fits across held-out opened papyri comparing simulated vs. photographic supervision and bare-tissue-in-outline responses. | [`vesuvius-b2-greek-letter-reader`](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader), [`vesuvius-b2-greek-letter-reader-paired`](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired), [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill) |
| 05 | [Correlated turn-number errors in repeated tracing of carbonized papyrus](papers/05-correlated-turn-number-errors-in-repeated-tracing.md) | [MD](papers/05-correlated-turn-number-errors-in-repeated-tracing.md) · [TeX](papers/latex/05-correlated-turn-number-errors-in-repeated-tracing.tex) · [PDF](papers/pdf/05-correlated-turn-number-errors-in-repeated-tracing.pdf) | Paired-seed winding fits on `3,522` hand-labelled points of `PHerc. 332` shared `466` (`FR20`, `κ = 0.90`) and `511` (`WC21`) identical wrong turns; `96` persisted after 5 mm smoothing. Embargoed subsection omitted. | [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin), [`faster-herculex`](https://github.com/mh0pe/faster-herculex) |
| 06 | [Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography](papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) | [MD](papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) · [TeX](papers/latex/06-identifying-written-face-from-ct-fibres-and-gaps.tex) · [PDF](papers/pdf/06-identifying-written-face-from-ct-fibres-and-gaps.pdf) | Label-free recto/verso orientation from raw CT fiber direction and air gaps (`103/200` pieces consistent across three placements). | [`vesuvius-megasheet-geometry`](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry), [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators), [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill) |
| 07 | [Executable research protocols and fault detection in scientific software written by artificial intelligence agents](papers/07-executable-research-protocols-and-fault-detection.md) | [MD](papers/07-executable-research-protocols-and-fault-detection.md) · [TeX](papers/latex/07-executable-research-protocols-and-fault-detection.tex) · [PDF](papers/pdf/07-executable-research-protocols-and-fault-detection.pdf) | `171/415` registered rules (`41%`) were computable in real runs (`38/40` blind recoding agreement, `κ = 0.89`); `36` matched changes caught `17` vs `22` (`3` overlap). Embargoed paragraph omitted. | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill), [`vesuvius-worklog`](https://github.com/mh0pe/vesuvius-worklog) |
| 08 | [Repeatability of candidate letter identifications after retracing Herculaneum papyrus in the same scan](papers/08-repeatability-of-letter-identifications-after-retracing.md) | [MD](papers/08-repeatability-of-letter-identifications-after-retracing.md) · [TeX](papers/latex/08-repeatability-of-letter-identifications-after-retracing.tex) · [PDF](papers/pdf/08-repeatability-of-letter-identifications-after-retracing.pdf) | `11/48` candidate letters (`22.9%`) repeated across 22 scrolls; controlled recuts gave `25/44` reference (`57%`) vs `5/21` back marks (`24%`, ratio `2.39`, 95% CI `1.06–5.35`). | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill), [`marks-between-scans`](https://github.com/mh0pe/marks-between-scans), [`vesuvius-b2-greek-letter-reader`](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) |
| 09 | [A mirror-asymmetry test for writing on ink maps of Herculaneum papyri](papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md) | [MD](papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md) · [TeX](papers/latex/09-mirror-asymmetry-test-for-writing-on-ink-maps.tex) · [PDF](papers/pdf/09-mirror-asymmetry-test-for-writing-on-ink-maps.pdf) | Asymmetric capitals led `330/104` (share `0.76`, 95% CI `0.72–0.80`) vs `354/371` symmetric across 115 sharp maps (104 units, 5 scrolls). Embargoed subsection omitted. | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill) |
| 11 | [Physical signs and blank-face controls for distinguishing ink from fibre in Herculaneum papyri](papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md) | [MD](papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md) · [TeX](papers/latex/11-physical-signs-and-blank-face-controls-ink-vs-fibre.tex) · [PDF](papers/pdf/11-physical-signs-and-blank-face-controls-ink-vs-fibre.pdf) | Roughness contrast `−0.60`, bright layer beneath bare marks (`3.9` vs `3.1`), back-based calibration `59.5%` vs `49.4%` (`PHerc. 841`) and `33.7%` vs `49.1%` (fragments). Embargoed subsection omitted. | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill), [`fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps), [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators) |
| 13 | [Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators](papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) | [MD](papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) · [TeX](papers/latex/13-numerical-reproducibility-of-papyrus-ink-maps.tex) · [PDF](papers/pdf/13-numerical-reproducibility-of-papyrus-ink-maps.pdf) | 96 px tile-grid shifts flip `5,072` binary decisions vs `8` for `FP16`+`FP32`-sum; exact `T4` ↔ `TPU v5e-1` SHA-256 parity across 36 maps. | [`fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps), [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators), [`DomRusso2/reader-v5#4`](https://github.com/DomRusso2/reader-v5/pull/4) |
| 14 | [Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches](papers/14-non-uniqueness-in-exact-turn-assignments.md) | [MD](papers/14-non-uniqueness-in-exact-turn-assignments.md) · [TeX](papers/latex/14-non-uniqueness-in-exact-turn-assignments.tex) · [PDF](papers/pdf/14-non-uniqueness-in-exact-turn-assignments.pdf) | Quantifies exact objective-value ties in `HerculeX` turn-assignment graphs with an independent min-cost flow certificate. | [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin), [`faster-herculex`](https://github.com/mh0pe/faster-herculex) |
| 16 | [Repeatability of blinded vision-model judgments of papyrus sheet continuity in computed tomography](papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md) | [MD](papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md) · [TeX](papers/latex/16-repeatability-of-blinded-vision-model-sheet-continuity.tex) · [PDF](papers/pdf/16-repeatability-of-blinded-vision-model-sheet-continuity.pdf) | Readers caught `68/68` planted switches yet repeated only `20/40` real verdicts (`κ = 0.27`); `Qwen2.5-VL` (`11/40`) and `SmolVLM2` (`14/39`) showed near-chance repeatability. Embargoed Test E omitted. | [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill), [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin) |
| 18 | [When the published Vesuvius surface-scoring formula rewards merged sheets in synthetic masks](papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md) | [MD](papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md) · [TeX](papers/latex/18-when-vesuvius-surface-score-rewards-merged-sheets.tex) · [PDF](papers/pdf/18-when-vesuvius-surface-score-rewards-merged-sheets.pdf) | Across 132 recall/noise/merge cells (24 synthetic cases), merging raises the implemented score in `91` separate-sheet and `85` spiral cells (`99` and `106` host default at singleton depth); embargoed measured-cube subsection omitted. | [`cut-and-rejoin`](https://github.com/mh0pe/cut-and-rejoin) |
| 19 | [Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage](papers/19-papyrus-surface-area-census-34-scans.md) | [MD](papers/19-papyrus-surface-area-census-34-scans.md) · [TeX](papers/latex/19-papyrus-surface-area-census-34-scans.tex) · [PDF](papers/pdf/19-papyrus-surface-area-census-34-scans.pdf) | Estimates ~`311,500 cm²` one-sided papyrus area across 34 scans (`0.975` calibration ratio on `PHerc. 139`; embargoed specimen subsection removed). | [`vesuvius-megasheet-geometry`](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry), [`vesuvius-atlas-30k-crosswalk`](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk), [`vesuvius-hunt-skill`](https://github.com/mh0pe/vesuvius-hunt-skill) |
| 20 | [Silent loss of precision in transposed convolutions on a tensor processing unit during papyrus surface segmentation](papers/20-tpu-transposed-convolution-precision-loss.md) | [MD](papers/20-tpu-transposed-convolution-precision-loss.md) · [TeX](papers/latex/20-tpu-transposed-convolution-precision-loss.tex) · [PDF](papers/pdf/20-tpu-transposed-convolution-precision-loss.pdf) | `torch_xla` drops `mat_mul_precision()` on transposed and backward convolutions (`0.01735` → `0.0000014` single-layer diff; `441` → `11` voxel flips on `PHerc. 172`, `Dice` `0.086202` → `0.086212`; embargoed whole-network subsection omitted). | [`pytorch/xla#9779`](https://github.com/pytorch/xla/pull/9779), [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators), [`fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps), [`pytorch_xla_conv_precision.csv`](data/pytorch_xla_conv_precision.csv) |
| 21 | [Local sub-voxel surface transfer and downstream contrast evaluation across reconstructed Herculaneum micro-CT volumes](papers/21-local-sheet-registration-across-rebuilt-ct-scans.md) | [MD](papers/21-local-sheet-registration-across-rebuilt-ct-scans.md) · [TeX](papers/latex/21-local-sheet-registration-across-rebuilt-ct-scans.tex) · [PDF](papers/pdf/21-local-sheet-registration-across-rebuilt-ct-scans.pdf) | Across 1,047 sites on 18 paired `vctomo-pag1000` scrolls, local `72³` block correlation yields `0.192` vox pooled LOO p90 (`1,046/1,047` within `0.50` vox) vs `20.440` median copied; 8-sheet `Reader V3 + V5` contrast test stays inconclusive (`1.1996×`, 95% CI `0.60–1.58`). | [`marks-between-scans`](https://github.com/mh0pe/marks-between-scans) |
| 22 | [Machine-checked formal equivalence and bit-exact algorithmic acceleration in virtual unrolling pipelines](papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md) | [MD](papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md) · [TeX](papers/latex/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.tex) · [PDF](papers/pdf/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.pdf) | `379` Lean 4.37.1 theorems (standard axioms only, `7` mutants rejected), `7/7` equivalence suites, `PantheonSim` B200 parity CI, and bit-exact/bounded upstream speedups (`13.8–14.5×` `reader-v5#4`, `56.8–62.9×` local `villa#3246` pre-`664678b`, `1.7–2.3×` `herculex#21`). | [`fast-ink-maps`](https://github.com/mh0pe/fast-ink-maps), [`vesuvius-accelerators`](https://github.com/mh0pe/vesuvius-accelerators), [`faster-herculex`](https://github.com/mh0pe/faster-herculex), [`reader-v5#4`](https://github.com/DomRusso2/reader-v5/pull/4), [`villa#3246`](https://github.com/ScrollPrize/villa/pull/3246), [`#3249`](https://github.com/ScrollPrize/villa/pull/3249), [`#3250`](https://github.com/ScrollPrize/villa/pull/3250), [`pytorch/xla#9779`](https://github.com/pytorch/xla/pull/9779), [`herculex#21`](https://github.com/adambetka2/herculex/pull/21) |

## Upstream Benchmark Data & Charts

- [`data/reader_v5_uint8_normalise.csv`](data/reader_v5_uint8_normalise.csv) · [`assets/charts/reader-v5-uint8-normalise.png`](assets/charts/reader-v5-uint8-normalise.png) — exact 256-bin `uint8` histogram/LUT normalization for `DomRusso2/reader-v5` ([#4](https://github.com/DomRusso2/reader-v5/pull/4)).
- [`data/villa_intensity_sampling.csv`](data/villa_intensity_sampling.csv) · [`assets/charts/villa-intensity-sampling.png`](assets/charts/villa-intensity-sampling.png) — chunk-grouped Zarr sampling & exact `uint8` histogram stats for `ScrollPrize/villa` ([#3246](https://github.com/ScrollPrize/villa/pull/3246)); updated at commit `664678b` to preserve exact `(z, y, x)` proposal order on foreground and sparse-label paths (value-for-value match across 9 runs on `384³` crops of `PHerc0139`, `PHerc0814`, `PHerc1203`; CSV/chart above predate `664678b` and should be re-timed if citing throughput).
- `ScrollPrize/villa` ([#3249](https://github.com/ScrollPrize/villa/pull/3249)) — WSM checkpoint loading with `weights_only=True, mmap=True` (`3.65×` faster load, `3.68×` lower `VmHWM` on the 2.57 GB DINOvol checkpoint, `0.0` diff on `PHerc0814`/`PHerc1203`/`PHerc0139`; benchmark table in PR description).
- `ScrollPrize/villa` ([#3250](https://github.com/ScrollPrize/villa/pull/3250)) — WSM Goldstein branch-cut residue-aware phase unwrapping & winding/UV geometry QA (`100.00%` coverage, `384³` scroll benchmark in PR description).
- `adambetka2/herculex` ([#21](https://github.com/adambetka2/herculex/pull/21)) · [`mh0pe/faster-herculex`](https://github.com/mh0pe/faster-herculex) — `1.7–2.3×` faster byte-identical CPU `unroll-trace` and `6.0×` faster single-core incremental min-cut turn solver (`10,883/10,883` SHA-256 identical files across 12 configs; raw CSV & chart in `faster-herculex`).
- [`data/pytorch_xla_conv_precision.csv`](data/pytorch_xla_conv_precision.csv) · [`assets/charts/pytorch-xla-conv-precision.png`](assets/charts/pytorch-xla-conv-precision.png) — Cloud TPU v5e `mat_mul_precision` propagation measurements for `pytorch/xla` ([#9779](https://github.com/pytorch/xla/pull/9779)).
- [`data/equivalence_proofs_summary.json`](data/equivalence_proofs_summary.json) — formal equivalence proof receipts across `TurboLean`, `PastaLean`, `ClangIR`, and `zword` (7/7 proof suites passing).

<details open>
<summary><strong>Rendered benchmark charts (deterministic PNGs from <code>data/*.csv</code>)</strong></summary>

![reader-v5 exact 256-bin uint8 histogram/LUT normalise() vs stock sorting](assets/charts/reader-v5-uint8-normalise.png)

![ScrollPrize/villa chunk-grouped Zarr sampling and exact uint8 stats](assets/charts/villa-intensity-sampling.png)

![pytorch/xla propagating mat_mul_precision() to ConvTranspose and Conv backward](assets/charts/pytorch-xla-conv-precision.png)

</details>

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

Expected output (without optional CT dependencies installed; the 3 `BenchRealScrollsCoverageTests` run when `numpy`, `scipy`, `opencv`, `zarr`, and `vc_delta3d` are present):

```text
test_fetch_public_assets_discovers_public_and_excludes_private (test_build_worklog.BuildWorklogTests.test_fetch_public_assets_discovers_public_and_excludes_private) ... ok
test_filter_excludes_non_vesuvius_and_self_prs (test_build_worklog.BuildWorklogTests.test_filter_excludes_non_vesuvius_and_self_prs) ... ok
test_render_groups_by_month_and_project_with_empty_months_and_custom_url (test_build_worklog.BuildWorklogTests.test_render_groups_by_month_and_project_with_empty_months_and_custom_url) ... ok
test_repo_aliases_deduplicates_renamed_repo_prs (test_build_worklog.BuildWorklogTests.test_repo_aliases_deduplicates_renamed_repo_prs) ... ok
test_rolling_months_year_boundary (test_build_worklog.BuildWorklogTests.test_rolling_months_year_boundary) ... ok
test_update_readme_is_idempotent (test_build_worklog.BuildWorklogTests.test_update_readme_is_idempotent) ... ok
test_lut_normalisation_and_stats_edge_cases (test_cov_worklog_full.BenchRealScrollsCoverageTests.test_lut_normalisation_and_stats_edge_cases) ... skipped 'numpy, scipy, opencv, zarr, and vc_delta3d required'
test_main_end_to_end_offline_with_fallbacks (test_cov_worklog_full.BenchRealScrollsCoverageTests.test_main_end_to_end_offline_with_fallbacks) ... skipped 'numpy, scipy, opencv, zarr, and vc_delta3d required'
test_open_s3_zarr_and_fetch_or_load_crop_caching (test_cov_worklog_full.BenchRealScrollsCoverageTests.test_open_s3_zarr_and_fetch_or_load_crop_caching) ... skipped 'numpy, scipy, opencv, zarr, and vc_delta3d required'
test_build_all_charts_into_temp_dir (test_cov_worklog_full.BuildChartsCoverageTests.test_build_all_charts_into_temp_dir) ... ok
test_fetch_prs_pagination_errors_and_open_states (test_cov_worklog_full.BuildWorklogFullCoverageTests.test_fetch_prs_pagination_errors_and_open_states) ... ok
test_fetch_public_assets_error_and_edge_branches (test_cov_worklog_full.BuildWorklogFullCoverageTests.test_fetch_public_assets_error_and_edge_branches) ... ok
test_http_get_json_headers_and_parsing (test_cov_worklog_full.BuildWorklogFullCoverageTests.test_http_get_json_headers_and_parsing) ... ok
test_update_readme_missing_markers_and_main_entrypoint (test_cov_worklog_full.BuildWorklogFullCoverageTests.test_update_readme_missing_markers_and_main_entrypoint) ... ok
test_url_and_alias_helpers (test_cov_worklog_full.BuildWorklogFullCoverageTests.test_url_and_alias_helpers) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.244s

OK (skipped=3)
```

### Refresh Worklog & Rebuild Benchmark Charts

```bash
# Sync owned asset catalog and rolling 3-month changelog into README.md
python3 scripts/build_worklog.py

# Render deterministic PNG charts from data/*.csv (requires Pillow + DejaVu Sans)
python3 scripts/build_charts.py

# Regenerate LaTeX sources and PDFs for all 18 preprints (requires XeLaTeX + DejaVu fonts)
python3 scripts/build_preprints.py --compile-pdf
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

Code and scripts are MIT licensed ([`LICENSE`](LICENSE)). Scroll CT crops referenced by upstream benchmarks come from [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`: Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, and W. Brent Seales, *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT*, 2023). Linked Hugging Face releases carry the per-asset licenses (`MIT` or `CC BY-NC 4.0`) listed in the catalog above. No scroll CT arrays or model weights are committed in this repository.
