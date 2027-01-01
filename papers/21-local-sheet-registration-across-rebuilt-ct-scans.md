# Local sub-voxel surface transfer and downstream contrast evaluation across reconstructed Herculaneum micro-CT volumes

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/21-local-sheet-registration-across-rebuilt-ct-scans.tex) · [PDF](pdf/21-local-sheet-registration-across-rebuilt-ct-scans.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the 18-scroll `vctomo-pag1000` geometric transfer benchmark (1,047 matched sites), nine transferred published sheets, eight project-traced sheets, and the paired downstream sharpness and ink-contrast evaluations. Sealed and reserved specimens excluded from this study are not named or measured here; 10 of the 18 paired scrolls are aggregated in Table 1 while full open-data comma-separated values (CSV) files are hosted in `mh0pe/marks-between-scans`. Per-block Fourier shell correlation source files are not bundled in the public CSV, and no human visual adjudication or head-to-head `HARMOS` v2 benchmark at matched sites has been run.

> **Correction, 1 January 2027:** An earlier version said that 811 of 5,811 measured places on `PHerc. 9B` were empty on the rebuilt volume. It is the old volume that is masked there. `move_sheet.py` had counted places masked on either volume as empty on the rebuilt one. The affected counts and sentences are corrected. No error figure changes.

## Abstract

Reprocessing raw X-ray micro-computed tomography projections can sharpen carbonized papyrus structure while displacing voxel coordinates enough to break existing surface meshes. This study evaluates whether local block correlation preserves sheet identity across the rebuilt reconstructions released on 23 December 2026 and whether sharper volumes improve uncalibrated ink-reader separation. Across 1,047 matched sites on 18 paired scrolls, copying coordinates directly yielded a pooled median error of 20.440 voxels (90th percentile 42.596, maximum 69.008; 1 of 1,047 within 0.50 voxel), reflecting an axial stretch of 2.61–3.36 voxels per 1,000. Whole-scroll affine and thin-plate-spline transforms lowered pooled leave-one-out 90th-percentile error to 0.946 and 1.042 voxels, respectively. Measuring shifts locally in up to six disjoint neighboring cubes by least-squares correlation reduced pooled error to 0.065 median and 0.192 at the 90th percentile (1,046 of 1,047 within 0.50 voxel), and an independent phase-correlation reference gave 0.375 pooled. Transferring nine published sheets yielded leave-one-out 90th-percentile errors of 0.060–0.330 voxel. Although mid-band Fourier shell correlation sharpness rose on both tested scrolls (+0.086 and +0.076), an eight-sheet paired ink-contrast test remained inconclusive against its 1.20× target (1.1996×, 95% confidence interval 0.60–1.58), and separate window and area-under-the-curve checks showed small negative deltas (−0.0004 and −0.0034). Local correlation preserves layer identity on rebuilt scans, but sharper reconstructions do not establish stronger ink reading without recalibration.

**Keywords** · volumetric registration, virtual unwrapping, micro-computed tomography, least-squares correlation, Fourier shell correlation, ink detection

## 1. Introduction

Virtual unrolling accumulates years of surface meshes (`tifxyz` coordinate grids), ink maps, and manual annotations defined in the voxel frame of a specific tomographic reconstruction. When improved reconstruction algorithms—such as the Vesuvius Challenge's 23 December 2026 `vctomo-pag1000` release [1]—recompute 3D volumes from the same raw X-ray projections, practitioners face two distinct questions. First, **geometric transfer**: how accurately can a sheet traced on the older reconstruction be carried to the identical papyrus wrap on the rebuilt volume? Because Herculaneum papyrus sheets sit roughly 149–223 µm apart (about 16–26 voxels at 8.64–9.36 µm) [2], even a global displacement of 9–42 voxels jumps straight across neighboring wraps if coordinates are copied unchanged. Second, **downstream scientific utility**: if the rebuilt volume is measurably sharper and surfaces are transferred to within a fraction of a voxel, do existing ink detectors separate written papyrus from blank backing papyrus more strongly on the new volume?

For the geometric problem, prior public work includes `HARMOS` (`vctomo-align`, MIT) by Andreas Hadjinicolaou [3], which builds on the Challenge's `volume-registration` tooling [4] across 19 rebuilt scrolls. Its 24 December 2026 documentation reports 90th-percentile errors of 0.38–0.97 voxel by scroll, and its 31 December 2026 v2 documentation models 5 missing slices, 1,050-slice helical view-phase tables, and a 3D residual grid, reporting 0.09–0.66 per-scroll p90 (0.38 pooled over 3,606 correlation-matched points) in <1–2 s offline. Other public transfer tools include `scroll-relink`, `scan-bridge`, and `carryover`. Rather than fitting a global parametric model offline, `marks-between-scans` [5] tests whether local `72³`-voxel least-squares block correlation streamed along each sheet eliminates residual non-affine distortion left by whole-scroll affine or thin-plate-spline fits.

For the downstream problem, improved spatial sharpness in X-ray computed tomography (CT) is easily conflated with improved ink readability. Carbonized ink on carbonized papyrus creates weak, easily confounded contrast; a sharper reconstruction raises spatial frequency power across papyrus fibers, air gaps, and noise alike, which can raise detector activations on both written and blank faces simultaneously. Evaluating front-to-back ratio against a prespecified 1.20× target provides a direct falsification test of the assumption that sharper geometry-matched volumes automatically improve uncalibrated readers.

## 2. Data

**Paired micro-CT volumes.** All geometric transfer evaluations pair pre-rebuild (`old`) and 23 December 2026 `vctomo-pag1000` (`new`) reconstructions derived from the same raw projection datasets in the Vesuvius Challenge Open Data store (**CC BY-NC 4.0**, `vc-delta3d`-compressed `.vcd3d.zarr` archives) [1, 6]. Across the 18 paired scrolls indexed in `pairs.json` of `mh0pe/marks-between-scans` [5], 9 pairs have 8.640 µm isotropic voxels and 9 pairs have 9.362 µm isotropic voxels. Both volumes in each pair share identical nominal voxel pitch. Sealed and reserved specimens excluded from this study are not named or measured here; in Table 1, 8 open-data scrolls referenced in published-sheet and downstream records are reported individually (`PHerc. 9B`, 139, 211, 343, `343P`, 814, 1203, 1218), and the remaining 10 paired scrolls in the 18-scroll cohort are summarized in aggregate. Full per-scroll and per-site CSVs (`results/scrolls.csv`, `results/places.csv`, `results/sheets.csv`) are archived publicly in `mh0pe/marks-between-scans` [5].

**Published and project-traced sheets.** Nine published `tifxyz` meshes from the open-data store were transferred end to end (`results/sheets.csv`): two on `PHerc. 9B`, two on `PHerc. 139`, one on `PHerc. 211` (attributed in `metadata.json` to Priyank Aranke, First Letters Prize), one on `PHerc. 343` (attributed in `metadata.json` to Erwin Nieuwlaar, First Letters Prize), and three on `PHerc. 814`. Neither named maker has reviewed or endorsed this work; `metadata.json` (read 28 December 2026) listed no maker for the other seven published sheets. Eight additional project-traced sheets totaling 12.0 cm² were carried across `PHerc. 1218` (`j46`, `j28`, `j125`, `j33`, `j222`), `PHerc. 1203` (`j268`, `j161`), and `PHerc. 343P` (`face1`). Three early-December `vctomo-pag1000` rebuilds (`PHerc. 172`, `PHerc. 306B`, `PHerc. 125`) supplied an auxiliary crop correlation and tracer check.

**Sharpness and ink-contrast evaluations.** Mid-band Fourier shell correlation (FSC) sharpness (0.10–0.50 cycles/voxel) was measured against 2.2–2.4 µm higher-resolution reference scans on 40 blocks of `PHerc. 1203` and 36 blocks of `PHerc. 343P`. The paired downstream ink test evaluated 8 sheets (36 cm², 480 maps) at depth 0 and threshold 0.50 using two public detectors, **Reader V3** (`ScrollPrize/villa`) [4] and **Reader V5** (`DomRusso2/reader-v5`, weights **CC BY-NC 4.0**, not redistributed) [7], alongside window-level delta checks on `PHerc. 172` (10 windows) and `PHerc. 343P` (linear area under the curve (AUC)). A separate label-shift sensitivity diagnostic summarized 1,385 fields.

**Sign convention and coordinate storage.** A shift vector `s = (s_z, s_y, s_x)` satisfies `new(x + s) ≈ old(x)` in `(z, y, x)` voxel coordinates. In `results/places.csv`, `(z, y, x)` stores the **lower corner** of each `96³`-voxel evaluation block, so its center lies at `(z+48, y+48, x+48)`.

## 3. Methods

**Site sampling and ground-truth reference (`check_scrolls.py`).** For each of the 18 paired scrolls, 60 candidate `96³` blocks were drawn uniformly with fixed random number generator (RNG) seed 1203 between 3% and 97% of volume height and 5% to 95% in `y` and `x`, retaining chunks with `> 97%` nonzero voxels and intensity standard deviation `> 18` (1,080 drawn total). Eight sites spanning the sampled height initialized an axial linear shift guess via Hann-windowed 3D phase-weighted cross-correlation (`160³` boxes, spectral exponent 0.7, accepting peak-to-std `> 60`). At each sampled block, if fewer than 90% of voxels in the shifted `new` `96³` block exceeded intensity 1, the site was recorded as underfilled on the rebuilt scan. Otherwise, coarse integer shift followed by iterative sub-voxel least-squares refinement (`shift.fine`) established the primary reference shift `true` (`Ref-1`), accepting sites with post-alignment normalized cross-correlation `r >= 0.85` (`match >= 0.85`).

**Sub-voxel least-squares block correlation (`shift.fine`).** Both cubes are smoothed with a Gaussian kernel (`σ = 1.0` voxel) and cropped by an 8-voxel margin on all six faces to suppress boundary interpolation artifacts. Over up to 6 Gauss-Newton iterations, `new` is trilinearly resampled (`order=1`, `mode="nearest"`), both blocks are z-score normalized, and the 3×3 gradient normal matrix `M` with Tikhonov damping `1e-9 + 1e-6 * trace(M)` solves for the incremental shift update (clipped to `[-1, +1]` voxel per axis, stopping early when `max(|d|) < 1e-3`). The returned match score is the mean elementwise product of the normalized aligned interiors.

**Cross-validated estimators.** Accepted sites per scroll were sorted by `z` and partitioned into three contiguous height folds:

1. **Copied coordinates (`copied`).** Zero shift (`‖true‖₂`).
2. **Height-split global affine (`formula`).** Ordinary least squares fitting `s = A (p / 1000) + b` (12 parameters) on the other two height thirds and evaluated on the held-out third.
3. **Whole-scroll leave-one-out (LOO) affine and thin-plate spline (`compare_warp.py`).** Each accepted site is held out in turn and predicted from all other accepted sites of the same scroll via (a) a 12-parameter affine least-squares fit (`affine`) and (b) `scipy.interpolate.RBFInterpolator` with `kernel="thin_plate_spline"` and `degree=1` (`warp`).
4. **Local disjoint-cube transfer (`spot`).** Around the center of the held-out `96³` block, up to six neighboring `72³` cubes offset by `±100` voxels along `z`, `y`, or `x`—sharing no voxel with the target block—are aligned using `shift.fine` initialized from `formula`. Neighbors meeting `> 90%` occupancy (`old > 0`, `new > 1`) and `r > 0.85` are kept; when at least 3 neighbors survive, their mean shift estimates the target (`‖spot - true‖₂`).
5. **Independent second reference (`spot2`).** Using the same `spot` prediction, an independent shift `true2` (`Ref-2`) is computed on a centered `64³` sub-block via `skimage.registration.phase_cross_correlation` with a 3D Hann window, `upsample_factor=20`, and `normalization=None`, yielding `‖spot - true2‖₂`.

**Sheet transfer (`move_sheet.py`).** Given a `tifxyz` mesh, cell spacing is inferred from median grid step lengths. Eight `160³` boxes spaced along sheet height provide the linear initial guess (or constant median if fewer than 3 boxes pass or height span `< 1,500` voxels). Measurement sites spaced every `apart = 80` voxels (clamped to `>= cell` spacing) are grouped into spatial neighborhoods and refined in `72³` cubes (`r > 0.85`). Two outlier-rejection passes discard sites whose residual from a Gaussian-weighted local linear fit (`shift.field`, bandwidth `0.7 * width`, where `width = max(130, 0.8 * apart)`) exceeds `max(0.6, 3 * median(e))`. For validation, every fifth surviving site (`index % 5 == 0`) is held out and predicted solely from the remaining 80%. Each cell of the mesh is then shifted using all surviving sites, while cells farther than `2.5 * apart` (200 voxels at default `apart = 80`) from the nearest valid measurement are set to `NaN` (and zeroed in `mask.png` if present).

**VC3D round-trip and downstream contrast test.** Exact coordinate round-trip fidelity inside Volume Cartographer 3D (VC3D) was audited on `PHerc. 343P` (`face1`) across 17 surface-normal depth offsets (-8 to +8). Downstream ink contrast compared paired `old` and `new` maps across 8 sheets (36 cm², 480 maps, depth 0, threshold 0.50) by counting detector-positive pixels on written versus blank-back faces (`written / back` ratio), evaluating the rebuilt-to-old gain against a prespecified 1.20× threshold, both raw and grey-matched, plus per-reader breakdowns (`V5` and `V3`).

## 4. Results

### 4.1 Global coordinate shifts and 18-scroll site benchmark

Across the 1,080 sites drawn on 18 scroll pairs (60 per scroll), 1,047 sites (96.9%) were matched on the rebuilt volume, 27 (2.5%) were underfilled on the rebuilt scan (12 on `PHerc. 343P`, 4 on `PHerc. 358`, and 11 across the other 16 scrolls combined), and 6 (0.6%) failed the `r >= 0.85` correlation floor. Thirteen of the 27 blocks are empty there (the 12 on `PHerc. 343P` and one on `PHerc. 1203`). The other 14 are 10–90% filled, and five of those are below 90% on the old scan as well. Linear regression of `shift_z` against lower-corner `z` confirmed a systematic axial stretch in the `vctomo-pag1000` rebuilds: 3.22–3.36 voxels per 1,000 across the 9 scans at 8.640 µm and 2.61–2.88 voxels per 1,000 across the 9 scans at 9.362 µm.

**Table 1. Per-scroll and aggregate 90th-percentile displacement errors (voxels).** Eight open-data scrolls named in the published-sheet and downstream evaluations are shown individually; the remaining 10 paired scrolls are aggregated. Full per-scroll rows appear in `mh0pe/marks-between-scans` (`results/scrolls.csv` and `results/places.csv`).

| Scroll / cohort | Found / drawn | Underfilled | Weak | Copied | Affine (LOO) | Thin-plate spline (LOO) | Local `spot` | `scikit-image` `spot2` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PHerc. 9B | 59 / 60 | 0 | 1 | 20.37 | 0.79 | 0.81 | **0.19** | 0.41 |
| PHerc. 139 | 59 / 60 | 0 | 1 | 41.57 | 0.97 | 0.70 | **0.25** | 0.42 |
| PHerc. 211 | 59 / 60 | 1 | 0 | 45.23 | 0.72 | 0.54 | **0.13** | 0.17 |
| PHerc. 343 | 59 / 60 | 1 | 0 | 47.34 | 1.01 | 1.36 | **0.24** | 0.47 |
| PHerc. 343P | 47 / 60 | 12 | 1 | 11.27 | 0.57 | 0.38 | **0.15** | 0.40 |
| PHerc. 814 | 60 / 60 | 0 | 0 | 42.93 | 0.50 | 0.39 | **0.11** | 0.16 |
| PHerc. 1203 | 58 / 60 | 2 | 0 | 40.57 | 0.51 | 0.44 | **0.13** | 0.20 |
| PHerc. 1218 | 60 / 60 | 0 | 0 | 62.30 | 1.08 | 1.14 | **0.18** | 0.47 |
| 10 other paired scrolls (range; median) | 586 / 600 | 11 | 3 | 23.40–43.50 (39.43) | 0.41–1.42 (0.97) | 0.36–1.46 (1.10) | **0.09–0.34** (0.18) | 0.12–0.54 (0.40) |
| **All 18 scrolls (range across scrolls)** | **1,047 / 1,080** | **27** | **6** | **11.27–62.30** | **0.41–1.42** | **0.36–1.46** | **0.09–0.34** | **0.12–0.54** |

Across all 18 scrolls, local disjoint-cube estimation (`spot`) outperformed the better of the two global parametric models (`min(affine, warp)`) at every scroll, by factors of 2.53–8.89× from the rounded `results/scrolls.csv` percentiles (median 4.25×; reported as 2.5–8.5× in `marks-between-scans` from unrounded values). Using the independent `scikit-image` phase-correlation reference (`spot2`), 17 of 18 scrolls remained within 0.50 voxel at the 90th percentile; one scroll in the 10-scroll aggregate reached 0.54 voxel.

**Table 2. Pooled displacement-error distributions across all `n = 1,047` matched sites (`results/places.csv`).** Affine (`LOO`) and thin-plate spline (`LOO`) rows are recomputed directly from `results/places.csv` using `compare_warp.py`'s exact leave-one-out specification.

| Estimator | Median (vox) | 90th pct (vox) | Maximum (vox) | Sites `≤ 0.50` vox |
|---|---:|---:|---:|---:|
| Copied coordinates (`copied`) | 20.440 | 42.596 | 69.008 | 1 / 1,047 (0.1%) |
| Whole-scroll affine, 3-fold height split (`formula`) | 0.532 | 1.131 | 3.693 | 477 / 1,047 (45.6%) |
| Whole-scroll affine, LOO (`affine`) | 0.469 | 0.946 | 3.824 | 579 / 1,047 (55.3%) |
| Thin-plate spline, LOO (`warp`) | 0.366 | 1.042 | 3.463 | 669 / 1,047 (63.9%) |
| **Local disjoint-cube fit (`spot`)** | **0.065** | **0.192** | **0.615** | **1,046 / 1,047 (99.9%)** |
| Independent `scikit-image` reference (`spot2`) | 0.115 | 0.375 | 1.998 | 1,000 / 1,047 (95.5%) |

The single site where `spot` exceeded 0.50 voxel reached 0.615 voxel (with `spot2 = 1.043` voxel). For context, `marks-between-scans` records a direct `Ref-1` versus `Ref-2` floor of 0.09 voxel median and 0.32 voxel 90th percentile, indicating that the remaining gap between `spot` and `spot2` is comparable to sub-voxel estimator disagreement itself.

### 4.2 Transfer of nine published sheets and eight additional carried sheets

**Table 3. Published `tifxyz` sheets transferred end to end (`results/sheets.csv`).** Total wall time was 2,197 s (36.6 min) on 8 processors across 207,798 valid cells (14,847 retained measurement sites, 2,973 held out for 1-in-5 LOO validation).

| Scroll | Sheet ID | Maker (`metadata.json`) | Median shift (min–max), vox | LOO mid / p90, vox | Places used / empty | Masked cells | Time (s) |
|---|---|---|---:|---:|---:|---:|---:|
| PHerc. 9B | `20250511200236` | unnamed | 8.82 (2.24–15.58) | 0.131 / 0.287 | 2,124 / 332 | 1,563 | 334 |
| PHerc. 9B | `20250919124917` | unnamed | 12.99 (2.20–25.40) | 0.121 / 0.245 | 2,868 / 479 | 2,114 | 437 |
| PHerc. 139 | `20260302000001` | unnamed | 12.91 (5.83–19.30) | 0.099 / 0.287 | 2,877 / 0 | 0 | 408 |
| PHerc. 139 | `20260422000000` | unnamed | 23.83 (21.64–26.15) | 0.027 / 0.060 | 1,391 / 0 | 0 | 206 |
| PHerc. 211 | `20261028201525` | Priyank Aranke | 21.96 (19.46–24.22) | 0.036 / 0.063 | 1,482 / 0 | 0 | 196 |
| PHerc. 343 | `20261007213123` | Erwin Nieuwlaar | 22.03 (19.16–25.07) | 0.155 / 0.330 | 1,774 / 0 | 0 | 251 |
| PHerc. 814 | `20260225160055` | unnamed | 37.81 (35.10–40.26) | 0.049 / 0.123 | 578 / 0 | 0 | 103 |
| PHerc. 814 | `20260226113324` | unnamed | 42.12 (39.16–44.56) | 0.049 / 0.088 | 883 / 0 | 0 | 127 |
| PHerc. 814 | `20260226121302` | unnamed | 42.14 (39.15–44.57) | 0.049 / 0.102 | 870 / 0 | 0 | 135 |

Every transferred published sheet stayed well below 0.34 voxel at the 90th percentile (0.060–0.330 voxel p90; 0.027–0.155 voxel median). On `PHerc. 9B`, 811 of 5,811 measured places (14.0%, approximately one in seven) could not be compared because the old volume is masked there (748 on the old volume only, 63 on both, none on the rebuilt volume only), causing 3,677 cells beyond the 200-voxel support radius to be cleared and zeroed in `mask.png`. No cell was lost on the seven sheets from `PHerc. 139`, 211, 343, and 814.

In addition, eight project-traced sheets (12.0 cm²) across `PHerc. 1218` (`j46`, `j28`, `j125`, `j33`, `j222`), `PHerc. 1203` (`j268`, `j161`), and `PHerc. 343P` (`face1`) achieved LOO median errors of 0.045–0.137 voxel, p90 errors of 0.093–0.357 voxel, post-transfer CT correlation 0.939–0.986, and wall times of 50–118 s. On `PHerc. 343P` (`face1`), VC3D round-trip serialization preserved `56,381/56,381` points at 0.00 voxel error across `17/17` surface-normal depths (-8 to +8). Across three early-December `vctomo-pag1000` rebuilds (`PHerc. 172`, `PHerc. 306B`, `PHerc. 125`), crop `Q017` CT correlation rose from 0.102 to 0.949 after transfer, with surface-tracer agreement `Dice@2 = 0.8675`.

### 4.3 Mid-band sharpness versus downstream ink-reader contrast

**Table 4. Sharpness, downstream ink-contrast falsification test, and label-shift sensitivity (`results/downstream_and_sharpness.csv`).**

| Evaluation | Scope | Measurement | Reference / CI | Outcome note |
|---|---|---|---|---|
| FSC mid-band sharpness (`0.10–0.50` cyc/vox) | `PHerc. 1203` vs `2.2–2.4` µm ref | `0.720 → 0.800` (reported `+0.086`) | `40/40` blocks | Sharper CT, not ink readability |
| FSC mid-band sharpness (`0.10–0.50` cyc/vox) | `PHerc. 343P` vs `2.2–2.4` µm ref | `0.760 → 0.830` (reported `+0.076`) | `36/36` blocks | Sharper CT, not ink readability |
| Paired positive pixels (depth `0`, `@0.50`) | `8` sheets, `36` cm², `480` maps | Written `43,911 → 60,406` (`+37.6%`) | Back `8,327 → 9,549` (`+14.7%`) | Both faces increased (`V3 + V5`) |
| Combined front-to-back ratio (`V3 + V5`) | Same `8` sheets | `5.27 → 6.33` (`1.1996×`) | 95% CI `0.60–1.58`; grey-matched `1.199×` | **Inconclusive** vs `1.20×` target |
| Per-reader front-to-back ratio | Same `8` sheets | V5 `1.25×` | 95% CI `[1.08, 1.45]` | Above `1.00×`, spans `1.20×` |
| Per-reader front-to-back ratio | Same `8` sheets | V3 `1.10×` | 95% CI `[0.53, 1.54]` | Wide interval, spans `1.00×` |
| Window check | `PHerc. 172` (`10` windows) | `Δ = -0.0004` | Rebuilt minus old | Negligible negative delta |
| Linear AUC check | `PHerc. 343P` | `Δ = -0.0034` | Rebuilt minus old | Small negative delta |
| Label-shift sensitivity | `1,385` fields | `69–77%` of gain erased at `0.22` mm | `100%` erased at `0.43` mm | `0.22` mm ≈ `25` vox at `8.6–9.4` µm |

Although `PHerc. 1203` and `PHerc. 343P` showed uniform mid-band FSC gains across all `40/40` and `36/36` tested blocks, the paired `Reader V3 + V5` contrast test missed—and had far too wide a confidence interval to resolve—its prespecified 1.20× target (1.1996×, 95% CI 0.60–1.58). Importantly, total written-face detections rose +37.6%, but blank-back detections also rose +14.7%, and grey-level matching left the combined ratio essentially unchanged (1.199×). Notice also a minor reporting detail in the archived FSC rows: the displayed endpoints round to `0.720 → 0.800` and `0.760 → 0.830` (simple differences 0.080 and 0.070), whereas the recorded paired deltas are +0.086 and +0.076, reflecting unrounded block-level summaries whose underlying per-block files are not bundled in `results/`.

## 5. Negative results and sources of error

- **Global parametric warps leave ~1-voxel residuals.** Adding thin-plate-spline flexibility across the 60 sites of a scroll reduced the median pooled error (`0.469 → 0.366` voxel) and increased the fraction within 0.50 voxel (`55.3% → 63.9%`), yet actually worsened the pooled 90th-percentile error (`0.946 → 1.042` voxel) and several individual scrolls (`PHerc. 343`: `1.01 → 1.36`; `PHerc. 1218`: `1.08 → 1.14`; `PHerc. 343P` improved `0.57 → 0.38`). Sparse scroll-wide splines extrapolate poorly when non-affine reconstruction distortion varies locally or near volume margins.
- **Unresolved ink-contrast gain on sharper rebuilds.** The 1.20× front-to-back contrast target was not cleared (1.1996×, 95% CI 0.60–1.58), `PHerc. 172` (10 windows) yielded `Δ = -0.0004`, and `PHerc. 343P` linear AUC yielded `Δ = -0.0034`. Higher FSC mid-band correlation therefore failed to guarantee higher uncalibrated ink separation.
- **Missing papyrus regions.** Thirteen of 1,080 random blocks (12 on `PHerc. 343P`, one on `PHerc. 1203`) were empty in the `vctomo-pag1000` volumes. On two `PHerc. 9B` sheets, `811/5,811` measured places were masked in the old volume, although the rebuilt volume has papyrus at 781 of them. Masking and `NaN` marking prevent hallucinated sheet extrapolation across missing CT signal, at the cost of 3,677 dropped cells on `PHerc. 9B`.
- **Sensitivity to residual registration drift.** At 8.6–9.4 µm/voxel, a 0.22 mm displacement (~25 voxels, right inside the 9–42 voxel shift range of raw coordinate copying) erased 69–77% of measured ink-evaluation gain across 1,385 fields, and 0.43 mm erased 100%. Copying coordinates directly across rebuilds therefore destroys downstream evaluation validity, even if a reader still activates on papyrus texture.
- **Reference-free floor.** On `PHerc. 139`, one site gave `spot = 0.380` and `spot2 = 1.998` (`results/places.csv`), illustrating that Hann-windowed phase cross-correlation on a smaller `64³` cube can disagree sharply with `72³` gradient least squares in low-contrast or repetitive-layer neighborhoods.

## 6. Limitations

- **Same-session reconstructions only.** Every tested pair comprises two reconstructions of the *same* X-ray projection dataset sharing identical voxel size. Re-mounted scans from different physical sessions—where scrolls rotate, compress, settle, or bend non-locally—were not evaluated and are outside `move_sheet.py`'s assumptions.
- **No manual visual verification.** All correlations, residuals, and sheet masks were computed automatically; no human expert inspected the 1,047 sites or transferred meshes by eye.
- **No head-to-head benchmark with `HARMOS` v2 at matched sites.** Published `HARMOS` v1/v2 numbers (0.38–0.97 voxel p90 and 0.09–0.66 / 0.38 pooled p90 over 3,606 points) come from that project's documentation and are cited for context only, not benchmarked on the same 1,047 sites.
- **Sparse-papyrus and edge dropout.** Sites with low occupancy (`< 90%`) or weak correlation (`r <= 0.85`) are dropped, and thin or torn edges more than 200 voxels from a valid cube are masked out.
- **Uncalibrated readers and wide confidence intervals.** The downstream test ran existing `Reader V3` and `Reader V5` weights trained on pre-rebuild volumes without fine-tuning on `vctomo-pag1000`. The 1.1996× point estimate sits 0.0004× below 1.20× with a 95% CI spanning 0.60–1.58, so the test neither proves nor rules out a modest true gain, especially for `V5` (`1.25× [1.08, 1.45]`).
- **Missing per-block FSC source tables.** `results/downstream_and_sharpness.csv` stores summary lines only; the 0.006 rounding discrepancy between displayed endpoints and reported FSC deltas cannot be reconciled to individual blocks from the public CSV alone.
- **Aggregate cohort reporting.** To respect open-data naming hygiene in this preprint, 10 of the 18 paired scrolls are summarized in aggregate in Table 1, while complete public CSVs reside in `mh0pe/marks-between-scans`.
- **AI-authored analysis.** Code, checks, and text were produced by AI agents under author direction without peer review.

## 7. Discussion

The registration results separate two distinct effects inside the `vctomo-pag1000` release. First, a smooth axial scale mismatch of roughly 0.26–0.34% (2.61–3.36 voxels per 1,000) accounts for nearly all of the 11–62 voxel displacement encountered when copying coordinates directly. Second, once an affine or thin-plate-spline fit removes that global trend, roughly 0.4–1.5 voxels (p90) of spatially varying residual remain. Because `72³` least-squares correlation uses local papyrus fiber and layer texture directly along the sheet, it removes most of that residual (0.09–0.34 voxel p90) without relying on a global parametric hypothesis about helical view-phase tables or missing slices. Conversely, `move_sheet.py` requires streaming CT blocks (103–437 s per published sheet on 8 processors), whereas pre-fitted parametric models like `HARMOS` v2 (`vctomo-align`) [3] transfer bulk point clouds offline in `<1–2` s. The two approaches suit complementary workflows: parametric transforms for fast bulk re-indexing when `~0.4–0.7` voxel accuracy suffices, and local block correlation when sub-0.35-voxel sheet placement or missing-papyrus masking is needed.

Two scientific implications stand out for downstream ink evaluation. First, the label-shift diagnostic (69–77% of gain erased at 0.22 mm; 100% at 0.43 mm) shows that coordinate transfer is not optional bookkeeping: raw copied coordinates routinely jump a full wrap or more, invalidating cross-reconstruction evaluations. Second, proving sub-voxel alignment (0.06–0.33 voxel p90 on published sheets, 0.00 voxel VC3D round-trip on `PHerc. 343P` `face1`) **isolates** reconstruction quality from misalignment—and once isolated, the gain from `vctomo-pag1000` for uncalibrated readers becomes uncertain rather than dramatic. Higher mid-band FSC (+0.076 to +0.086) confirms stronger correlation with high-resolution CT structure, yet uncalibrated `Reader V3 + V5` activations rose on blank backs as well as written fronts (+14.7% vs +37.6%). Evaluating whether `vctomo-pag1000` genuinely improves **readable ink** will require detectors recalibrated or retrained on rebuilt volumes, paired with blank-back and shuffled controls [8] rather than sharpness proxies alone.

## 8. Conclusions

Copying `tifxyz` coordinates directly from earlier scans onto 23 December 2026 `vctomo-pag1000` rebuilds fails catastrophically (20.440 voxels median, 42.596 p90 error; `1/1,047` within 0.50 voxel), erasing most or all downstream evaluation gain. Whole-scroll affine (0.41–1.42 vox p90) and thin-plate-spline (0.36–1.46 vox p90) transforms recover the correct papyrus layer but leave sub-to-single-voxel local residuals driven by non-affine distortions beyond the 2.61–3.36 vox/1,000 axial stretch. Local `72³`-voxel least-squares correlation across disjoint neighboring cubes achieves 0.09–0.34 voxel per-scroll p90 (0.192 pooled; 99.9% `≤ 0.50` voxel), corroborated by an independent `scikit-image` phase-correlation reference (0.375 pooled p90; `17/18` scrolls `≤ 0.50` voxel), and transfers nine published sheets at 0.060–0.330 voxel LOO p90 while leaving 3,677 cells empty on `PHerc. 9B`, where the old volume is masked. Despite clear mid-band FSC sharpness gains on `PHerc. 1203` and `PHerc. 343P`, the paired uncalibrated `Reader V3 + V5` ink-contrast ratio (1.1996×, 95% CI 0.60–1.58) remains inconclusive against 1.20×, with small negative deltas on `PHerc. 172` and `PHerc. 343P`. Sharper CT volumes and sub-voxel geometry transfer are necessary foundations, not proof of superior ink reading without reader recalibration and blinded validation.

## 9. Contributions and acknowledgements

Implementation, evaluations, and manuscript drafting were carried out by artificial intelligence (AI) agents under author direction; no external papyrologist or registration specialist has reviewed this preprint. Prior work on `vctomo-pag1000` registration by **Andreas Hadjinicolaou** (`HARMOS` v1/v2, `AndreasHad04/vctomo-align`, MIT) [3] preceded this toolkit and is acknowledged as prior art; its transforms were not used to produce our measurements. We credit **Priyank Aranke** (published `PHerc. 211` sheet 20261028201525, First Letters Prize) and **Erwin Nieuwlaar** (published `PHerc. 343` sheet 20261007213123, First Letters Prize), neither of whom has reviewed or endorsed this work, as well as Domenico Russo for **Reader V5** (`DomRusso2/reader-v5`, weights `CC BY-NC 4.0`, not redistributed) [7], the Vesuvius Challenge team for **Reader V3** (`ScrollPrize/villa`, MIT) [4], the authors of `vc-delta3d` (MIT), and the Vesuvius Challenge and scroll-holding institutions for open-data scans and meshes (`CC BY-NC 4.0`) [1, 6].

## 10. Data and code availability

- **Code and CSV benchmark archive (MIT code; derived CSVs/slices `CC BY-NC 4.0`):** [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans) (`move_sheet.py`, `check_scrolls.py`, `compare_warp.py`, `shift.py`, `results/places.csv`, `results/scrolls.csv`, `results/sheets.csv`, `results/downstream_and_sharpness.csv`, `DATA.md`).
- **Underlying micro-CT volumes and published sheets (`CC BY-NC 4.0`):** [Vesuvius Challenge Open Data](https://scrollprize.org/data) (`https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/`). No CT volumes, `Reader V3`/`V5` weights, or `CC BY-NC 4.0` ink maps are redistributed here.
- **Data attribution & license:** Scroll-derived data and measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`) [6].

## References

1. Giorgio Angelotti, Stephen Parsons, Sean Johnson, Elian Rafael Dal Prà, Johannes Rudolph, Paul Tafforeau, Alessandro Mirone, Paul Henderson, Hendrik Schilling, Forrest McDonald, David Josey, Youssef Nader, C. Seth Parker, W. Brent Seales. 2026. *Vesuvius Challenge - CT Scans of Herculaneum Papyri*. Registry of Open Data on AWS, CC BY-NC 4.0. https://scrollprize.org/data
2. Madison Steiner (`mh0pe`). 2026. *Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage*. Research preprint 19, `vesuvius-worklog`. https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/19-papyrus-surface-area-census-34-scans.md
3. Andreas Hadjinicolaou (`AndreasHad04`). 2026. *HARMOS (`vctomo-align`): Surface, label, and point transfer to rebuilt `vctomo` scans* (v1 documentation, 24 December 2026, commit `827c8a8`; v2 documentation, 31 December 2026, commit `9be08f2`). GitHub repository (MIT). https://github.com/AndreasHad04/vctomo-align
4. Vesuvius Challenge. 2026. *`ScrollPrize/villa`: `foundation/volume-registration` and Reader V3*. GitHub repository (MIT). https://github.com/ScrollPrize/villa
5. Madison Steiner (`mh0pe`). 2026. *`marks-between-scans`: Local sub-voxel surface transfer across reconstructed Herculaneum CT scans*. GitHub repository (MIT; derived data CC BY-NC 4.0). https://github.com/mh0pe/marks-between-scans
6. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* `arXiv:2304.02084`. https://arxiv.org/abs/2304.02084
7. Domenico Russo. 2026. *Reader V5: whole rows of letters on sheets it was never trained on*. GitHub `DomRusso2/reader-v5` (weights CC BY-NC 4.0). https://github.com/DomRusso2/reader-v5
8. Madison Steiner (`mh0pe`). 2026. *Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans*. Research preprint 02, `vesuvius-worklog`. https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/02-negative-controls-cross-resolution-ink.md
