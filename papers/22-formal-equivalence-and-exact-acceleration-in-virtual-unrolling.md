# Machine-checked formal equivalence and bit-exact algorithmic acceleration in virtual unrolling pipelines

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.tex) · [PDF](pdf/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the 379 Lean 4.37.1 machine-checked theorems in `mh0pe/fast-ink-maps`, seven mutated negative controls, seven cross-language equivalence suites (`equivalence_proofs_summary.json`), simulated B200 parity checks, and verified upstream optimizations including `DomRusso2/reader-v5#4`, `ScrollPrize/villa#3246`, `#3249`, `#3250`, `pytorch/xla#9779`, and `adambetka2/herculex#21` (`mh0pe/faster-herculex`). Exact proofs cover integer/ring arithmetic and abstract memory ordering; IEEE-754 floating-point rounding, `TF32`/`BF16` precision modes, silicon instruction fidelity, and spatial tile-grid effects require empirical checks. One private suite in `equivalence_proofs_summary.json` is summarized in aggregate without disclosing private repository paths.

## Abstract

Optimizations in virtual unrolling pipelines—custom graphics-processor kernels, quantized reductions, histogram normalization, chunk-grouped sampling, and compiler precision rewrites—can introduce silent semantic drift that corrupts measurements of carbonized papyrus. We present a falsification-first verification and acceleration suite combining machine-checked formal proofs, planted-bug negative controls, compiler and binary equivalence checks, simulated accelerator parity testing, and verified upstream optimizations. Six Lean 4.37.1 files contain 379 machine-checked theorems with zero unproven placeholders, zero native-evaluation shortcuts, and only standard axioms, paired with seven mutated negative-control theorems rejected by both Lean and TurboLean. These proofs capture an observed asynchronous-copy barrier race on Ampere processors (4 of 105 nondeterministic passes before repair; 0 of 98 after) and verify ordering for Blackwell tensor-memory kernels. All seven cross-language equivalence suites passed, including simulated B200 parity checks with zero-byte divergence. Applied upstream, 256-bin histogram and lookup-table normalization accelerated single-tile Reader V5 normalization by 13.838–14.532× with 4.13× lower peak memory and zero difference. Chunk-grouped Zarr sampling achieved 56.79–62.94× local speedup prior to ordering updates; companion pull requests reduced checkpoint peak memory 3.68×, added residue-aware phase unwrapping, cut tensor-processor decision flips from 441 to 11, and accelerated HerculeX processor sheet tracing 1.7–2.3× across 10,883 byte-identical files. Exact proofs certify integer arithmetic and abstract barriers, leaving floating-point precision modes and spatial discretization to empirical bounds.

**Keywords** · formal verification, Lean 4, virtual unwrapping, algorithmic acceleration, compiler equivalence, numerical reproducibility

## 1. Introduction

Processing multi-terabyte X-ray micro-computed tomography, or computed tomography (CT), scans of carbonized Herculaneum papyri requires tightly optimized pipelines across data loading, volumetric surface cutting, phase unwrapping, and neural ink detection [1, 2]. When readers and geometry kernels run at scale on cloud graphics processing units (GPUs) or tensor processing units (TPUs), optimization pressure is severe—yet silent semantic drift is uniquely dangerous. In virtual unrolling, an off-by-one neighbor index, a missing carry in a fixed-point reduction, an omitted lookup-table zero entry, or an asynchronous copy barrier placed one line too late can produce plausible-looking ink maps whose subtle numerical discrepancies masquerade as scientific signal or destroy cross-run repeatability.

Conventional output-parity tests catch gross regressions but struggle with three failure modes common in scientific systems code: (1) **rare data-dependent bugs** (such as carry overflow or edge clamping on extreme pixels), (2) **intermittent concurrency races** (such as shared-memory async copies arriving after a barrier only under certain warp schedules), and (3) **hidden precision downgrades** (such as compiler lowering silently dropping a requested precision mode on transposed or backward convolutions). Conversely, formal proofs over abstract integers and idealized memory models cannot certify physical floating-point rounding, undocumented silicon behavior, or spatial discretization choices.

This study combines machine-checked formal equivalence (`Lean 4.37.1`, `TurboLean`, `PastaLean`), compiler and binary equivalence (`ClangIR`, `zword`), planted-bug negative controls, and simulated B200 GPU parity testing (`PantheonSim`) [8] with measured, bit-exact or error-bounded algorithmic accelerations across the Vesuvius Challenge software ecosystem. We explicitly draw the boundary between what is mathematically proven and what must remain empirically bounded.

## 2. Data

**Benchmark inputs and open-data crops.** Algorithmic microbenchmarks draw on open-data Vesuvius Challenge Herculaneum CT volumes (`CC BY-NC 4.0`) [1, 2]:
- `DomRusso2/reader-v5#4` (`reader_v5_uint8_normalise.csv`): single-tile (1 tile each on `PHerc. 814`, `PHerc. 1203`, `PHerc. 139`) and pooled 4-process multi-pass timings (12, 48, and 96 tiles across the three scrolls combined).
- `ScrollPrize/villa#3246` (`villa_intensity_sampling.csv`): 2,000 samples across 27 local Zarr chunks on `PHerc. 814`, `PHerc. 1203`, and `PHerc. 139`, plus 100 samples across 64 live S3 Hypertext Transfer Protocol (HTTP) chunks on `PHerc. 814`.
- `pytorch/xla#9779` (`pytorch_xla_conv_precision.csv`): Cloud TPU v5e (`PyTorch/XLA 2.9.0`, `libtpu 0.0.21`) benchmarks on a stride-1 3D convolution probe (27,648 input-grad and 3,456 weight-grad outputs), a 64-conv DRUNet (3 `ConvTranspose2d` layers) on a `PHerc. 139` 64×64 crop (4,096 outputs), and a 178-conv 3D surface network (6 `ConvTranspose3d` layers) on a `PHerc. 172` `128³` crop (2,097,152 voxels).
- `mh0pe/fast-ink-maps` Blackwell `tcgen05` reader parity and throughput benchmarks [3]: 36 sheets (152.6 cm², 20.6 million middle-depth pixels) on `PHerc. 1545` and 27 reference files across three published pieces of `PHerc. 841`.
- `mh0pe/vesuvius-accelerators` [4]: `exact3` FP64 trilinear sampling and neighbor lookup benchmarks (>1.4M queries on `PHerc. 332`).
- `mh0pe/faster-herculex` and `adambetka2/herculex#21` [10]: 12 alternating benchmark configurations (46 runs, 10,883 emitted files verified by SHA-256) on `PHerc. 332`, `PHerc. 1203`, and `PHerc. 1299` slabs and blocks, plus standalone turn-number solver puzzles (`small-1299`, `1299-z2304-3072`).

**Formal proof artifacts and receipts.** Proof inventories and hashes come directly from `mh0pe/vesuvius-worklog/data/equivalence_proofs_summary.json` (generated `2026-12-31T20:26:00Z`), `mh0pe/fast-ink-maps/ten/proof/PROOFS.md`, and the `.lean` source files under `mh0pe/fast-ink-maps/proof/` and `mh0pe/fast-ink-maps/ten/proof/lean/`. No unpublished readings, sealed specimens, or `CC BY-NC 4.0` model weights are included or redistributed.

## 3. Methods

**Lean 4.37.1 proofs and axiom gate.** All kernel and histogram proofs in `mh0pe/fast-ink-maps` target `leanprover/lean4:v4.37.1` using only Lean's standard library, checked with both `lake build` and `turbo-lean check` (`turbo-lean 0.1.0`, commit `4cdd6eb2`, `--kernel standard`). Every positive proof file is required to contain zero `sorry`, zero `native_decide`, and depend solely on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). To falsify the checker itself and confirm that mutated hypotheses do not pass vacuously, each proof series pairs with a negative-control file (`Wrong.lean`, `Wrong4.lean`, `Wrong5.lean`, `WrongLut.lean`, `WrongChunk.lean`, `WrongRefactor`) introducing a single deliberate semantic bug; Lean and `TurboLean` must reject every mutant.

**Cross-language equivalence toolchain.** Refactored Python, C99, and C++ compiler paths were audited in `equivalence_proofs_summary.json` using four complementary tools:
1. **`PastaLean`:** `py2lean` plus `Lean 4.31.0` in lock-free prove mode (zero `lake` invocation) for Python function equivalence plus mutation testing.
2. **`TurboLean`:** `turbo-lean 0.1.0` plus `Lean 4.37.1` (`--kernel standard`) for interface-hashed theorem packs and module-level regression gating.
3. **`ClangIR`:** `clang 20.0.0git` (`explyt/clangir`, commit `71c88721df93df83b1e432794ad088b74c3ac3ab`) comparing lowered intermediate representation (IR) across refactored C/C++ implementations and rejecting planted mutants. Where `clangir-clang` lacked OpenMP header support (`omp.h` `__malloc__(omp_free)`), parity was checked via `gcc` + `objdump` raw machine bytes + `zword` + differential `ctypes`.
4. **`zword`:** `zword 0.2.6` (commit `6c4807691b93`, `x86_64-unknown-linux-gnu`) for compiled symbol-level equivalence verification.

**Simulated B200 GPU continuous integration (CI) (`PantheonSim`) [8].** To run GPU parity checks without physical datacenter hardware on every pull request (PR), GitHub Actions CI in both `fast-ink-maps` and `vesuvius-accelerators` provisions a simulated NVIDIA B200 via `pantheongpu/pantheonsim` (Compute Unified Device Architecture (CUDA) 13.0, Ubuntu 24.04) [8]. In `fast-ink-maps`, `cut_on_card/cut.cu` (`nvcc -O2 -std=c++17 -fmad=false -cudart shared`) is tested against `cut_on_card/cut_cpu.cpp` (`g++ -O2 -std=c++17 -ffp-contract=off -fopenmp`) on a synthetic 3D scroll block pool, asserting 0-byte difference on every marked block and cut voxel; a CUDA test also exercises `near16` and packed `BF16` primitives in `ten/base.h`. In `vesuvius-accelerators`, `native/vesuvius_spatial_core.h` (`py_floordiv8`, `make_cell_key`, `lower_bound_i64`, and 27-cell spatial lookup) is compiled for `compute_80` and compared byte-for-byte against central processing unit (CPU) output alongside live `BudgetGuard` video random-access memory (VRAM) reservation checks.

**Algorithmic optimizations.**
- **Exact 256-bin `uint8` histogram + `cv2.LUT` (`DomRusso2/reader-v5#4`):** Replaces window sorting for 1st/99th percentile clipping, clamped median, and median absolute deviation (MAD) with fixed 256-bin frequency counts and lookup-table mapping, backed by `CountStats.lean`.
- **Chunk-grouped Zarr sampling (`ScrollPrize/villa#3246`):** Groups sample coordinates by Zarr chunk so each chunk is fetched and decoded once rather than per sample, paired with exact `uint8` histogram stats.
- **Memory-mapped safe checkpoint loading (`ScrollPrize/villa#3249`):** Loads the 2.57 gigabyte (GB) 3D winding surface model (WSM) checkpoint with `weights_only=True, mmap=True`.
- **Residue-aware phase unwrapping (`ScrollPrize/villa#3250`):** Implements 2-D plaquette-circulation residue detection, greedy nearest-partner Goldstein branch cuts (with optional cost bias and border tying), 4-neighbor breadth-first search (BFS) phase unwrapping, and integer turn indexing (`vesuvius_core.fields.unwrap`).
- **Compiler precision propagation (`pytorch/xla#9779`):** Propagates `mat_mul_precision()` to transposed and backward convolutions (`input_grad`, `weight_grad`, `ConvTranspose2d`, `ConvTranspose3d`), addressing legacy `nullptr` precision-config drops.
- **Incremental kept-flow turn cuts and parallel sheet search (`adambetka2/herculex#21` / `mh0pe/faster-herculex`) [10]:** Masks half-resolution structure-tensor eigendecompositions to `s_crest >= s_min`, splits interior spans for auto-vectorization, bins crest cells before sorting with a stable OpenMP merge sort (`hx_psort`), maintains one residual flow across steepest-descent cuts with patch tying and optional AVX-512 neighbor scans, and proves optimality term by term with fallback to HerculeX's original solver.

## 4. Results

### 4.1 Lean 4.37.1 proof corpus and planted-bug negative controls

**Table 1. Machine-checked Lean 4.37.1 files in `mh0pe/fast-ink-maps`.** Theorem counts were verified directly by parsing each `.lean` file (0 `sorry`, 0 `native_decide`, standard axioms only).

| Lean file | Lines | Theorems | Target component & verified properties |
|---|---:|---:|---|
| `ten/proof/lean/Second.lean` | 2,921 | 202 | Blackwell `tcgen05` convolution equivalence, neighbor indexing, carry-safe 96-bit sums, order-independent integer averages, `near16` rounding, barrier deadlock freedom (`Flow`, `Start`, `Alone`) |
| `ten/proof/lean/Third.lean` | 1,027 | 84 | Current planar-net start (`two`, `alone` in `start.cu`), window disjointness, overlap waits (`Planar.overlap_waits`), parity checks, ring-buffer safety |
| `ten/proof/lean/Fourth.lean` | 265 | 27 | Ampere A100 (`sm_80`) wide 3D step (`flown` in `ten/a100/flow80.cu`): row reuse (`18` vs `36` loads), copy-before-barrier race (`copies_there` vs `copies_late`), truncation bound (`81*M/2^23`) |
| `ten/proof/lean/Fifth.lean` | 130 | 10 | A100 fused planar upsample-plus-3×3 step (`climb` in `ten/a100/climb80.cu`): exact ring equivalence and multiply reduction (`17 C` vs `20 C`; `14 C` vs `19.25 C` at `320→256`) |
| `ten/proof/lean/Rewrite.lean` | 323 | 43 | Core first-writing theorems retained in second writing: overflow bounds, exact spread identity (`N*sum(q^2) - sum(q)^2`), softmax shift, blending, empty-region counting |
| `proof/CountStats.lean` | 143 | 13 | Exact 256-bin `uint8` histogram quantiles (`atCount_eq_kth`), clamped median (`median_clamped`), MAD (`mad_eq`), and 4-block additive counts (`blocks`) equivalent to merge-sort |
| **Total (positive files)** | **4,809** | **379** | **0 `sorry`, 0 `native_decide`, standard axioms only** |

All three paired negative-control files (7 mutated theorems, each preserving the original proof script) were rejected by both Lean 4.37.1 and `TurboLean`:
- `Wrong.lean` (3 mutants): `wrong_neighbour` (transposed `q/3` and `q%3`), `wrong_carry` (`add96` omitting the first carry), and `wrong_layers` (claiming `both_sets` holds for 14 layers, where four warps would hang).
- `Wrong4.lean` (2 mutants): `wrong_rows` (swapped registers for `p = 2, 3`) and `wrong_edge` (lower border placed one row early at `y = 16`).
- `Wrong5.lean` (2 mutants): `wrong_place` (omitting `+ 1` in `cls'`) and `wrong_line` (swapping even and odd lines).

**Distinguishing synchronization proofs by architecture.** Two distinct concurrency issues were formalized without conflating hardware models. On Ampere A100 (`sm_80`), `Fourth.lean` proves `copies_there` (wait for `cp.async` copies, then enter barrier ⇒ every thread's copy arrives before any thread reads) and `copies_late` (enter barrier before waiting ⇒ witness trace exists with `ready false 1 < come true 0`). This modeled the real 24 December 2026 (`19:23 UTC`) bug in `flow80.cu` that caused `4/105` passes to differ in `tests/again80.py` and up to `2/65,535` difference on repeated draws; moving the wait before the barrier dropped failures to `0/98` passes. Separately, on Blackwell `tcgen05` (`sm_100`/`sm_103`), `Second.lean` and `Third.lean` model parallel thread execution (PTX) instruction set architecture (ISA) 9.7.18.6.2 tensor-memory ordering (`order_not_promised` flagged earlier `flow_v2.cu` `RK = 3` and `start_v1.cu` sequences whose replacing and accumulating instructions differed in start/width), proving that current `flow.cu`, `start.cu`, `alone`, and `look0` either match start/width (`flow_one_keeps`, `start_keeps`, `look0_keeps`) or synchronize explicitly between overlapping windows (`Planar.overlap_waits`).

### 4.2 Cross-language equivalence suites (`equivalence_proofs_summary.json`)

Across all 7 suites tracked in `equivalence_proofs_summary.json` (`2026-12-31T20:26:00Z`), `7/7` passed. Table 2 summarizes the 6 public suites (the seventh covers a separate private repository and also passed: `ClangIR` `cir_diff = 0`, `ll_diff = 0`, `zword` `14/14`, `PastaLean` `2/2`, `TurboLean` `2/2`, all mutants rejected).

**Table 2. Public cross-language equivalence suites (`equivalence_proofs_summary.json`).**

| Suite | Target / branch | Positive checks passed | Negative controls rejected |
|---|---|---|---|
| `reader_v5` | `DomRusso2/reader-v5` (`04d1206`) | `PastaLean` `3/3`; `TurboLean` `9` thms (`0` bad axioms) | `MUTANT_omit_lut0_zero`; `WrongLut.lean` |
| `villa_and_xla` | `ScrollPrize/villa` & `pytorch/xla` (`525fceb`) | `PastaLean` `2/2`; `TurboLean` `22` thms (`VillaChunkEquiv.lean`); `ClangIR` `2/2` & `zword` `2/2` legacy `nullptr` (`48/48` bytes, filter diff `0`) | `MUTANT_local_offset_off_by_one`; `WrongChunk.lean`; `M1_ignore_precision_config_ptr`, `M2_hardcode_default_precision` |
| `verda_offload` (`vesuvius-accelerators`) | `f3ed04f` (5 C/header files) | `ClangIR` `4` pairs; `zword` `24` symbols; `ctypes` diff `2/2`; `pytest` `40/40` | `ClangIR` `4` mutants; `zword` `4` mutants |
| `downstream_repos` | `cut-and-rejoin`, `marks-between-scans`, `vesuvius-hunt-skill` | `ClangIR` `2` pairs (`0` cross-ABI `8v9` `.ll` diff); `zword` `8` symbols; `PastaLean` `3/3`; `pytest` `2/2` (`2` skip), `5/5`, `9/9` | `ClangIR` `4`; `zword` `4`; `PastaLean` `3` |
| `fast_ink_maps` | `355e90a` (`151` additive files) | `TurboLean` `6/6` files; `PastaLean` `5/5`; `pytest` `13/13`; forbidden scan `0/151` hits | `TurboLean` `3/3` (`Wrong*.lean`); `PastaLean` `4/4` |
| `turbolean_suite` | `leanprover/lean4:v4.37.1` (`29` jobs) | `7/7` modules, `40` thms (`ScansEquiv` `4`, `NeighborsEquiv` `4`, `UnionFindTurnEquiv` `3`, `TifxyzGridEquiv` `4`, `Cut37AndHaloEquiv` `4`, `FdCacheSafety` `4`, `VillaAndLutEquiv` `17`), `0` warnings | `WrongRefactor` (`rc = 1`) |

For `pytorch/xla`, the unpatched runtime probe failed (`FAIL transposed tf32=0 expected=0 got={2,2}`), whereas the repaired build passed (`OK: 28 runtime checks passed`).

### 4.3 Verified algorithmic accelerations and upstream pull requests

**Table 3. `DomRusso2/reader-v5#4`: Exact 256-bin `uint8` histogram + `cv2.LUT` normalization (`reader_v5_uint8_normalise.csv`).**

| Mode | Scroll(s) | Tiles | Orig p50 (ms) | Fast p50 (ms) | Speedup (p50) | Peak RAM (orig → fast, MB) | `max_abs_diff` |
|---|---|---:|---:|---:|---:|---:|---:|
| `single_tile` | `PHerc. 814` | 1 | 27.772 | 2.007 | **13.838×** | 51.16 → 12.39 (`4.13×`) | **0.0** |
| `single_tile` | `PHerc. 1203` | 1 | 28.130 | 1.990 | **14.132×** | 51.16 → 12.39 (`4.13×`) | **0.0** |
| `single_tile` | `PHerc. 139` | 1 | 28.216 | 1.942 | **14.532×** | 51.16 → 12.39 (`4.13×`) | **0.0** |
| `pool4_passes_1` | `814+1203+139` | 12 | 154.115 | 24.753 | **6.226×** | — | **0.0** |
| `pool4_passes_4` | `814+1203+139` | 48 | 579.763 | 131.302 | **4.415×** | — | **0.0** |
| `pool4_passes_8` | `814+1203+139` | 96 | 1,294.027 | 287.799 | **4.496×** | — | **0.0** |

**Table 4. `ScrollPrize/villa#3246`: Chunk-grouped Zarr intensity sampling (`villa_intensity_sampling.csv`).** Note that this CSV predates commit `664678b`, which enforces exact `(z, y, x)` proposal order on foreground and sparse-label paths (verified value-for-value across 9 runs on `384³` crops of `PHerc. 139`, `PHerc. 814`, `PHerc. 1203`); post-`664678b` throughput requires re-timing.

| Mode | Scroll | Samples | Chunk reads (orig → fast) | Orig p50 (ms) | Fast p50 (ms) | Speedup (p50) | Peak RAM (orig → fast, MB) | `max_stat_diff` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `local_zarr_2000` | `PHerc. 814` | 2,000 | 2,000 → 27 | 17,795.75 | 282.72 | **62.94×** | 8.46 → 8.52 | `5.493e-06` |
| `local_zarr_2000` | `PHerc. 1203` | 2,000 | 2,000 → 27 | 15,996.34 | 281.69 | **56.79×** | 5.93 → 8.47 | `5.493e-06` |
| `local_zarr_2000` | `PHerc. 139` | 2,000 | 2,000 → 27 | 17,422.88 | 282.04 | **61.77×** | 8.15 → 8.53 | `6.104e-06` |
| `live_s3_http_100` | `PHerc. 814` | 100 | 100 → 55 | 12,523.03 | 6,716.32 | **1.86×** | — | `6.104e-07` |

**Table 5. `pytorch/xla#9779`: Propagating `mat_mul_precision()` on Cloud TPU v5e (`pytorch_xla_conv_precision.csv`).**

| Suite / operation | Baseline (unmarked) | Repaired (`highest` marked) | Reduction | Reference & crop |
|---|---|---|---|---|
| Forward `Conv3d` (`max_abs_err`) | `0.00985` | `6.87e-7` | `14,337.7×` (MAE `29,100×`) | FP64 CPU, 3D stride-1 probe |
| Backward `input_grad` (`max_abs_err`) | `0.000409` | `2.15e-8` | `19,023.3×` (MAE `37,800×`) | FP64 CPU, `27,648` outputs |
| Backward `weight_grad` (`max_abs_err`) | `0.0196` | `2.50e-6` | `7,840.0×` (MAE `18,900×`) | FP64 CPU, `3,456` outputs |
| 64-conv DRUNet (`3` `ConvTranspose2d`, `max_abs_diff`) | `0.000416` (`61/64` marked) | `5.36e-7` (`64/64` marked) | `776.1×` (MAE `5.22e-5 → 5.64e-8`, `925.5×`) | FP32 CPU, `PHerc. 139` `64×64` crop |
| 178-conv 3D surface net (`6` `ConvTranspose3d`, flips) | `441` (`172/178` marked) | `11` (`178/178` marked) | `40.1×` (Dice `0.086202 → 0.086212` vs CPU `0.086219`) | FP32 CPU, `PHerc. 172` `128³` crop |

**Additional PRs and GPU kernels.** Two further `ScrollPrize/villa` PRs carry benchmark tables in their PR descriptions (no standalone CSV under `vesuvius-worklog/data/`):
- `ScrollPrize/villa#3249`: loading the 2.57 GB 3D segmentation checkpoint (WSM checkpoint) with `weights_only=True, mmap=True` reports 3.65× faster load, 3.68× lower `VmHWM` peak random-access memory (RAM), and 0.0 diff on `PHerc. 814`, `PHerc. 1203`, and `PHerc. 139`.
- `ScrollPrize/villa#3250`: WSM Goldstein residue-aware branch-cut phase unwrapping and winding/UV geometry QA reports 100.00% coverage on a `384³` scroll benchmark; the portable CPU implementation resides in `vesuvius_core.fields.unwrap` [4].
- In `mh0pe/fast-ink-maps` [3], grouped 5-depth Blackwell B200 runs on 36 `PHerc. 1545` sheets (152.6 cm²) ran in 255 s and 236 s (7.2× and 7.7× vs 1,825 s projected baseline; `1,480/1,480` byte-identical output files across all six new-program setups; `27/27` B200↔B300 byte parity on `PHerc. 841`). Against stock `BF16` Reader V5, `FP16`+`FP32`-sum differed by `1/254` in 8.5% of pixels (all but 24 within `2/254`; max `55/254`) while achieving 0.0000183 mean absolute error (MAE) vs `FP32` (max 0.00025) compared with 0.00064 (max 0.0040) for stock `BF16` (18–35× closer). In `mh0pe/vesuvius-accelerators` [4], CUDA `exact3` FP64 trilinear sampling matched CPU (`diff = 0`) at 0.2304 ms kernel / 5.866 ms e2e vs 50.048 ms CPU coherent (217.2× / 8.53×), and neighbor lookup matched the Numba reference byte-for-byte across >1.4M queries on `PHerc. 332`.
- **`adambetka2/herculex#21` (`mh0pe/faster-herculex`) [10]:** Across 12 alternating benchmark configurations (46 runs) on `PHerc. 332`, `PHerc. 1203`, and `PHerc. 1299`, CPU `--mode m7` tracing sped up by 1.73–2.27× (1.92× on `PHerc. 1299` whole-slab trace, 2.27× on `PHerc. 332` whole-slab trace, 1.01× on two-slab stitch), with **10,883/10,883** emitted files SHA-256 identical (excluding wall-clock `seconds` fields). Standalone single-core turn-number solving on `1299-z2304-3072` fell from 43.503 s to 7.244 s (6.0× with AVX-512; 9.785 s / 4.4× scalar `HX_TURNS_PLAIN=1`). Both `unroll/psort.h` and `level_solver.c`/`level_turns*.h` passed `ClangIR 20.0.0git` (0 `.cir`/`.ll` diff), `GCC -O2`/`-O3` `.so` SHA-256 parity, and `zword 0.2.6` equivalence while rejecting planted mutants (`< 0` → `<= 0` in `hx_lower`; `by == -1` → `by == -2` in `level_turns_engine.h`).

## 5. Negative results and sources of error

- **Rejected non-exact or slower GPU kernels.** In `mh0pe/vesuvius-accelerators`, hardware `tex3D<float>` interpolation ran faster (0.1072 ms) but caused 697,023 `uint8` diffs (coherent) and 615,158 (random) relative to FP64 trilinear sampling, so it was rejected. FP8 readers (4.5–12.7× slower, `maxD = 34`), TensorRT 10.16 (3.8–8.3× slower, personal recollection, no retained JSON), OptiX cold BVH (309 ms vs 0.41 ms CPU lookup), and B200 hardware deflate/LZ4 decompression (0.039 ms raw 2 MiB copy vs 0.087 ms + 0.93 ms CPU repack/decode) were likewise rejected.
- **Unrepaired `flow80.cu` barrier ordering.** As formalized by `copies_late` (`Fourth.lean`), waiting for `cp.async` *after* entering a barrier passed accuracy limits on `PHerc. 841` and 814 yet produced nondeterministic outputs (`4/105` passes differing, up to `2/65,535`). Output-tolerance checks alone would have missed this race.
- **Hardware batch-size dependence in library convolutions.** On A100 (`ten/a100/README.md`), cuDNN chose different accumulation orders when batch size varied between 4 and 8 squares, changing final digits by up to `9/65,535` until inputs were padded/grouped to fixed batches of 8.
- **Unverified PTX ordering in retired kernels.** Two retired Blackwell kernels (`flow_v2.cu` with `RK = 3` and `start_v1.cu`'s second convolution) issued replacing and accumulating matrix instructions with mismatched start/width descriptors; `order_not_promised` in `Second.lean` showed PTX ISA 9.7.18.6.2 does not guarantee their order.
- **Historical CSV drift on `#3246`.** `villa_intensity_sampling.csv` records `max_stat_diff` of `6.104e-07` to `6.104e-06` and predates commit `664678b`, which added exact `(z, y, x)` proposal-order preservation; pre-`664678b` timings cannot be quoted as post-`664678b` speedups without re-running.

## 6. Limitations

This work defines a sharp boundary between formal proof and empirical measurement:

- **Exact integer/ring arithmetic only.** Every Lean 4 theorem holds over exact integers (`Nat`/`Int`) or abstract commutative rings. IEEE-754 floating-point non-associativity, denormals, `TF32`/`BF16` precision modes (analyzed in companion precision preprint Paper 20 [9], alongside `pytorch/xla#9779`), and hardware rounding/truncation behavior are **not** formally proven. For example, the A100 matrix unit was measured empirically to truncate toward zero (`5.7, 21.5, 42.5, 84.4 × 2^-24` after `18, 72, 144, 288` instructions); `Fourth.lean`'s bound (`81*M/2^23`) holds *given* that measured model, not from vendor specification.
- **Hand-transcribed proof models.** Index formulas, loops, and barrier placements in `Second.lean`–`Fifth.lean` were transcribed manually from CUDA/Python source. A transcription mismatch or subsequent code edit would go unnoticed by Lean unless caught by runtime tests (`again80.py`, `server.sh`, `PantheonSim`).
- **Unmodeled GPU subsystems.** `PROOFS.md` explicitly excludes softmax and SiLU silicon implementations, NVIDIA library convolutions, host weight-packing routines, `permit`/`seen`/`free` tensor-memory counters, and newer kernels (`up.cu`, `down.cu`, `small.cu`, `mix`).
- **`PantheonSim` is not physical silicon timing.** Simulated B200 CI validates API execution, memory-budget telemetry, and 0-byte CPU-vs-GPU arithmetic parity without physical cards, but cannot measure real HBM bandwidth, power caps, or undocumented silicon instruction ordering.
- **Spatial discretization dominates arithmetic error.** As shown in companion preprint **Paper 13** [5], shifting the `Reader V5` tile grid by 96 px flipped **5,072 of 440,605** binary decisions at threshold 0.50, compared with **8** flips for `FP16` versus `FP32` (median area under the receiver operating characteristic curve (AUROC) change 0.0000 for both). Bit-exact kernel verification cannot substitute for robustness checks against spatial sampling and ground-truth labels.
- **No external benchmark or PR-table re-audit.** `ScrollPrize/villa#3249` and `#3250` metrics originate from PR descriptions without standalone comma-separated values (CSV) files in `vesuvius-worklog/data/`, and third-party fast readers (`inkrs`, `sheetstream`, `reader-v5-fast`) were not benchmarked head to head. All work was performed with AI agents under author direction and has not been peer reviewed.

## 7. Discussion

Combining lightweight formal proofs with runtime parity gates shifts the verification burden away from brittle end-to-end tolerance heuristics. Standard neural-network porting workflows often ask whether an optimized output looks close enough to the baseline; yet `copies_late` (`flow80.cu`) and `order_not_promised` (PTX ISA 9.7.18.6.2) demonstrate bugs that can pass mean-error checks almost every time while failing intermittently in production, and `pytorch/xla#9779` demonstrates silent precision loss that turns 11 boundary flips into 441 without raising any exception.

At the same time, formal methods should be scoped honestly to what they actually certify. Proving `CountStats.lean` eliminates the possibility that 256-bin histogram normalization diverges from sorting on *any* `uint8` input, enabling a 13.8–14.5× speedup and 4.13× RAM cut with `max_abs_diff = 0.0`—and rejecting `MUTANT_omit_lut0_zero` proves the check has teeth. Proving `Fourth.lean` eliminates register aliasing and async-copy barrier races under the modeled schedule. None of those theorems, however, reduce the 5,072 threshold flips produced by a 96 px tile-grid shift (Paper 13) [5], nor do they prove that a faster ink map detects true historical carbon ink rather than fiber texture. A trustworthy scientific pipeline treats formal equivalence, compiler IR checking, `PantheonSim` parity, precision audits (`TF32`/`BF16`/`FP16`/`FP32`), and spatial/label controls as non-interchangeable layers.

## 8. Conclusions

We machine-checked 379 Lean 4.37.1 theorems across six files in `mh0pe/fast-ink-maps` (0 `sorry`, 0 `native_decide`, standard axioms only), rejected 7 single-bug mutants across `Wrong.lean`, `Wrong4.lean`, and `Wrong5.lean`, passed `7/7` cross-language equivalence suites (`TurboLean`, `PastaLean`, `ClangIR`, `zword`) including a 40-theorem `Lean 4.37.1` suite, and verified 0-byte CPU-vs-GPU parity on simulated B200 hardware (`PantheonSim`). Backed by these checks, exact `uint8` histogram/`cv2.LUT` normalization (`DomRusso2/reader-v5#4`) delivered 13.838–14.532× single-tile speedup with 0.0 diff and 4.13× lower peak RAM, chunk-grouped Zarr sampling (`ScrollPrize/villa#3246`) cut local chunk reads from 2,000 to 27 (56.79–62.94× pre-`664678b`), and `mat_mul_precision()` propagation (`pytorch/xla#9779`) cut TPU v5e 3D surface-net decision flips from 441 to 11. Together with companion PRs (`ScrollPrize/villa#3249`, `#3250`) and Blackwell/Ampere kernels, these results show that large virtual unrolling speedups are achievable without sacrificing exact algebraic or concurrency invariants—provided floating-point rounding, `TF32`/`BF16` precision modes, hardware ordering assumptions, and spatial tile-grid effects remain bounded empirically.

## 9. Contributions and acknowledgements

Proofs, tooling, benchmarks, and manuscript text were prepared by artificial intelligence (AI) agents under author direction; no external formal-methods or papyrology reviewer has audited this preprint. Upstream software and formats credited include **Reader V5** by Domenico Russo (`DomRusso2/reader-v5`, weights `CC BY-NC 4.0`, not redistributed) [6], **Reader V3** and `villa` by the Vesuvius Challenge (`ScrollPrize/villa`, MIT) [7], `vc-delta3d` (MIT), **Lean 4**, **TurboLean**, **PastaLean**, **ClangIR**, **zword**, and **PantheonSim** (`pantheongpu/pantheonsim`). Scroll-derived measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**) [1, 2].

## 10. Data and code availability

- **Proof receipts and CSV benchmarks (MIT):** [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (`data/equivalence_proofs_summary.json`, `data/reader_v5_uint8_normalise.csv`, `data/villa_intensity_sampling.csv`, `data/pytorch_xla_conv_precision.csv`).
- **Lean 4.37.1 proof sources, CUDA kernels, and `PantheonSim` CI (MIT):** [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) (`proof/CountStats.lean`, `ten/proof/PROOFS.md`, `ten/proof/lean/*.lean`, `cut_on_card/`) and [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (`native/vesuvius_spatial_core.h`, `vesuvius_core/fields/`).
- **Upstream pull requests:** [`DomRusso2/reader-v5#4`](https://github.com/DomRusso2/reader-v5/pull/4), [`ScrollPrize/villa#3246`](https://github.com/ScrollPrize/villa/pull/3246), [`ScrollPrize/villa#3249`](https://github.com/ScrollPrize/villa/pull/3249), [`ScrollPrize/villa#3250`](https://github.com/ScrollPrize/villa/pull/3250), [`pytorch/xla#9779`](https://github.com/pytorch/xla/pull/9779), and [`adambetka2/herculex#21`](https://github.com/adambetka2/herculex/pull/21) (benchmark suite & patches: [`mh0pe/faster-herculex`](https://github.com/mh0pe/faster-herculex)).
- **Data attribution & license:** Scroll-derived inputs follow [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`) [2]. No CT volumes, `CC BY-NC 4.0` ink maps, or model weights are redistributed here.

## References

1. Giorgio Angelotti, Stephen Parsons, Sean Johnson, Elian Rafael Dal Prà, Johannes Rudolph, Paul Tafforeau, Alessandro Mirone, Paul Henderson, Hendrik Schilling, Forrest McDonald, David Josey, Youssef Nader, C. Seth Parker, W. Brent Seales. 2026. *Vesuvius Challenge - CT Scans of Herculaneum Papyri*. Registry of Open Data on AWS, CC BY-NC 4.0. https://scrollprize.org/data
2. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* `arXiv:2304.02084`. https://arxiv.org/abs/2304.02084
3. Madison Steiner (`mh0pe`). 2026. *`fast-ink-maps`: Blackwell B200/B300 CUDA ink-map rendering, on-card cutting, and Lean 4 proofs*. GitHub repository (MIT). https://github.com/mh0pe/fast-ink-maps
4. Madison Steiner (`mh0pe`). 2026. *`vesuvius-accelerators` (formerly `verda-offload`): Shared `vesuvius_core` package, C99/OpenMP kernels, and 3D field operators*. GitHub repository (MIT). https://github.com/mh0pe/vesuvius-accelerators
5. Madison Steiner (`mh0pe`). 2026. *Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators*. Research preprint 13, `vesuvius-worklog`. https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/13-numerical-reproducibility-of-papyrus-ink-maps.md
6. Domenico Russo. 2026. *Reader V5: whole rows of letters on sheets it was never trained on*. GitHub `DomRusso2/reader-v5` (weights CC BY-NC 4.0). https://github.com/DomRusso2/reader-v5
7. Vesuvius Challenge. 2026. *`ScrollPrize/villa`: Core Vesuvius Challenge toolkit*. GitHub repository (MIT). https://github.com/ScrollPrize/villa
8. PantheonGPU. 2026. *PantheonSim: Simulated NVIDIA B200 GPU CI environment*. GitHub repository. https://github.com/pantheongpu/pantheonsim
9. Madison Steiner (`mh0pe`). 2026. *Silent loss of precision in transposed convolutions on a tensor processing unit during papyrus surface segmentation*. Research preprint 20, `vesuvius-worklog`. https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/20-tpu-transposed-convolution-precision-loss.md
10. Madison Steiner (`mh0pe`). 2027. *`faster-herculex`: 1.7–2.3× faster byte-identical CPU sheet tracing and 6.0× faster incremental turn solver for HerculeX*. GitHub repository (MIT; sample puzzles/pictures CC BY-NC 4.0) and upstream pull request `adambetka2/herculex#21`. https://github.com/mh0pe/faster-herculex
