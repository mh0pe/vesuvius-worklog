# Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/19-papyrus-surface-area-census-34-scans.tex) · [PDF](pdf/19-papyrus-surface-area-census-34-scans.pdf)*

## Abstract

Estimating progress in virtual unrolling requires both the area already mapped and the area of papyrus available to map. We estimated one-sided surface area in 34 public Herculaneum computed tomography scans from the volume of predicted sheet material and the area per unit volume in 40 sampled boxes per scan. The census yielded approximately 311,500 cm². The within-scan uncertainty of 1.7–6.9% excludes systematic bias. In a prespecified calibration on 195 boxes between published turns of PHerc. 139, the mean ratio of estimated to reference area was 0.975 (95% interval 0.965–0.984). Alternative reference counts gave ratios of 0.87–1.00, and two indirect comparisons put the census 29% and 39% above their estimates. In a resolution check of 1,117 original sampling boxes across 30 acquisitions, the median acquisition ratio of eighth-size to full-resolution predicted volume was 0.9997. The pooled ratio was 0.9975. Two acquisitions of PHerc. 1203 gave estimates of 2,190 and 2,201 cm² within their shared field. Both used the same surface model. Across 25 rolls, project sheets carrying ink maps represented 13.8% of estimated papyrus area after overlap adjustment. Including public surfaces raised the estimate to 63%, with some within-set overlap unresolved. A separate viewer audit across 32 identifiers measured 14,356.68 of 32,780.15 cm² (43.80%) of already mapped native chart area. This share answers a display question. Estimation of physical completion still requires whole-roll calibration and verification that traces follow the intended layer.

**Keywords** · surface area, coverage estimation, virtual unwrapping, measurement error, papyrus

## 1. Introduction

The virtual unrolling of the Herculaneum papyri is measured in square centimetres, or in per cent of a roll, and a per cent needs a total. Fleischer estimated one from outside: height and diameter of about 600 closed rolls give 2.1 to 6.3 million cm² after a correction for shape [1, 2]. Nicolardi counts 659 unopened inventory units, 388 of them at least 11 cm high [3]. Counts of "papyri" mix whole rolls, parts and fragments [4]. The first roll unwrapped completely, PHerc. 1667, gave 31 turns and 1,231 cm² [5].

Shares quoted before a roll is finished can be far off. In June 2024, 700 cm² of PHerc. 1667 was called about 75% [6]. Against the 1,231 cm² published later it was 57%.

We estimated one-sided papyrus surface area within 34 public X-ray computed tomography (CT) scans and compared the estimate with independently tabulated areas where possible. Our search found no earlier total measured within these scans. We distinguish the inferred area of all papyrus from the area traced, the area carrying an ink map and the fraction of mapped geometry represented in a viewer.

A **turn** is one winding of a roll. A **surface prediction** is a network's marking of the voxels where it sees a papyrus sheet. A **traced surface** is a mesh that follows one sheet. A **follower** is a program that grows a small one, a patch of about 1 cm², from a start point. An **ink map**, or drawing, is a picture of a traced surface on which a network marks ink. All areas count one side of the sheet.

## 2. Data

**Scans.** 34 scans of 34 rolls and pieces from the open data of the Vesuvius Challenge [7]: 15 at 9.36 or 9.37 µm and 113 keV, 11 at 8.64 µm and 116 keV, seven taken at 2.4 µm and 77 or 78 keV and read at a quarter of their size (9.6 µm), and one taken at 2.2 µm and 111 keV and read at 8.86 µm. PHerc. 1447 is sealed by the project and left out. PHerc. 172, PHerc. 1667, and one embargoed specimen are not in the census either.

**Surface prediction.** The public "m7" prediction at threshold 0.2. It is the 3D network from the winning entry of the 2025 to 2026 surface detection contest [8]. Its card names 786 training volumes but not the rolls they came from. The organisers' paper lists PHerc. 139, 1667, 343P, 500P2 and MANBp as training samples of their own surface model [5], so m7 may have seen parts of these too.

**Traced surfaces.** The organisers' meshes, ATLAS-15K and ATLAS-30K [9, 10], whole-roll sheets made with HerculeX [11, 12], survey meshes [13], and this project's own.

**Protected windows.** On 14 rolls the project keeps places closed for blind tests. We give only sums over them.

**Parameter selection.** The cutoff and counting rules were developed on synthetic sheets†. No area measurement from a real scroll was used to set these parameters. The calibration in Section 4.2 evaluated the fixed procedure. A dagger (†) marks a figure that rests on the project's written pages, with no raw table opened by us.

## 3. Methods

**Predicted volume.** The model marks a thick frame outside many rolls, where the masked scan has no measured signal. This is known for PHerc. 332 [14]. We count a predicted voxel only where the scan is not zero, two coarse voxels in from the empty edge. The sum is taken on the stored copy at one eighth of the size, cutoff 120 of 255.

**Area per volume.** Around predicted voxels drawn at random we cut 40 boxes of 128 voxels a side at full size, so a place is drawn in proportion to the surface volume around it. Each box is counted twice. The first count uses Crofton's formula: crossings of the marked volume's edge along lines in 13 directions, weighted by solid angle [15]. The second cuts the box into 64 cells and takes, in each, the length of the vector made of the crossings along three axes, which is exact for one flat sheet. Both are halved, for one side.

**Census value.** Volume times mean area per volume, averaged over the two counts. The reported uncertainty combines the sampling standard error across boxes with half the difference between the two area estimators. Protected slices were never read. On 12 rolls their surface is carried over from the slices beside them: 34,257 cm², 11.0% of the total.

**Repeatability across acquisitions.** A later scan of PHerc. 1203 covers only about one fifth of the original height. We used the earlier affine registration fitted on 60 CT blocks and checked on 30 others, with a median error of 7.6 µm. The original acquisition used a 9.362 µm grid. The 2.403 µm scan supplied a 9.612 µm prediction grid after fourfold reduction along each axis. We kept coarse sampling cells whose centres projected inside the other scan and repeated the area calculation on each retained mask. We drew 40 calibration boxes separately for each scan over the common field. These boxes were sampled from predicted material and were not paired by location.

**Synthetic-sheet calibration.** We wrote the first count anew and ran it on flat made sheets, 3.3 to 5.8 voxels thick, in 24 random directions a setting. The mean was 0.995 to 1.004 of the truth; single directions gave 0.944 to 1.023. The eighth-size step is safe only if the small copy takes every eighth voxel. Averaging would lose about two thirds of the volume of sheets 3.3 voxels thick. In the 195 calibration boxes below the small copy holds 0.997 of the volume.

**Distance and flag.** The distance between sheets is the volume where the scan is not blank, divided by the surface. Surface away from any stack of sheets, or lying flat across the roll, is flagged as perhaps container or loose.

**Counting once.** For published surfaces (24 December) a surface counts only for the share of its points that lies more than 8 voxels from every surface counted before it. For PHerc. 172 each sheet is charged half of its shared part. On 28 December points were spread evenly over every surface. A point of ours counts unless a larger sheet of ours lies within 6 voxels, with normals within 30 degrees. A public point counts unless a sheet of ours or an earlier public set holds it. Overlaps inside one public set were taken out for the ATLAS patches only, so the public part is an upper figure.

**Area in the viewer.** A later audit starts with usable native faces on existing charts. For this paper we summed only the 32 identifiers outside the project seal, with 10,482 canonical charts. Copies and derived views are excluded. Each native face contributes the area of its two triangles to the 0.25 mm scanner cell containing its centre. For a given acquisition and cell the audit takes the largest single chart's total area in that cell. It does this separately for all usable faces and for those covered by a valid viewer quadrilateral on the same chart. We sum the areas across identifiers and divide the represented area by the usable mapped area. Running the count with the origin moved by half a cell checks sensitivity to grid placement.

**Calibration.** We drew 300 boxes of 128 voxels at random, without looking at the prediction, where at least 99% of the box lies between published turns of PHerc. 139 with consecutive numbers. Two repeated turns and the gap with a missing turn were left out. We kept the 195 boxes in which the raw scan shows a further sheet between two turns on at most 10% of the lines. In each we compared the census count, unchanged, with the area of the turns counted once (6 voxels, 30 degrees). The rule was written before the count: calibrated if the 95% ranges over boxes and over ten height blocks both lie within 0.9 to 1.1.

**Right sheet.** A follower starts at random points of published sheets without seeing them. We give the share of its area within 8 voxels (75 µm) of the starting sheet. Ranges come from 5,000 redraws of the published sheets.

**Marks and order.** The census is a measurement without a pass mark; the calibration had one, written first. The census values were committed at 00:33 UTC on 24 December 2026 and have not changed since. The checks of Section 4.2 were put together on 27 and 28 December, after the total was known.

## 4. Results

### 4.1 Estimated one-sided surface area across 34 scans

**Table 1. The census.** Unit: one scan. "Touched" is the area of all traced surfaces we could compare, counted once, with its share of the census value.

| Roll | Voxel, µm | Surface, cm² | Distance between sheets, µm | Flagged, % | Touched, cm² |
|---|---|---|---|---|---|
| PHerc. 343 | 8.64 | 13,417 ± 598 | 149 | 4.6 | 2,439 (18%) |
| PHerc. 306B | 8.64 | 11,852 ± 554 | 157 | 4.1 | 1,301 (11%) |
| PHerc. 1203 | 9.36 | 10,949 ± 468 | 175 | 2.0 | 8,201 (75%) |
| PHerc. 211 | 9.36 | 10,902 ± 498 | 175 | 2.9 | 5,401 (50%) |
| PHerc. 841 | 9.37 | 10,705 ± 559 | 183 | 2.7 | not counted |
| PHerc. 139 | 9.36 | 10,522 ± 470 | 177 | 2.1 | 4,761 (45%) |
| PHerc. 1545 | 9.36 | 10,417 ± 404 | 166 | 1.7 | 7,781 (75%) |
| PHerc. 1218 | 8.64 | 9,176 ± 433 | 154 | 4.7 | 6,816 (74%) |
| PHerc. 846B | 9.36 | 8,975 ± 405 | 160 | 2.6 | 8,061 (90%) |
| PHerc. 814 | 9.36 | 8,438 ± 309 | 158 | 0.7 | 324a (4%) |
| PHerc. 846A | 9.36 | 7,723 ± 300 | 172 | 5.3 | 6,583 (85%) |
| PHerc. MANB | 9.60 | 6,634 ± 301 | 240 | 37.8 | 2,750 (41%) |
| PHerc. 1451 | 9.60 | 4,396 ± 76 | 159 | 1.1 | 2,375b (54%) |
| PHerc. 1299 | 9.60 | 2,063 ± 47 | 168 | 0.1 | 355 (17%) |
| PHerc. 332 | 9.60 | 1,485 ± 31 | 169 | 0.8 | 934 (63%) |
| PHerc. 9B | 9.60 | 1,065 ± 18 | 175 | 0.8 | not counted |
| PHerc. MAN5 | 9.60 | 853 ± 31 | 218 | 1.1 | 124 (15%) |
| PHerc. 500P2 | 9.36 | 304 ± 21 | 207 | 10.2 | 140a (46%) |
| PHerc. 343P | 8.86 | 220 ± 13 | 223 | 30.8 | 30a (14%) |
| PHerc. MANBp | 9.60 | 34 ± 1 | 218 | 51.3 | 32a (94%) |
| 14 rolls with protected windows | 8.64 or 9.36 | 181,396 | 169 (middle) | 3.8 | 113,507 (70% of the 12 compared) |
| **All 34** | | **311,526** | 171 (middle) | 4.2 | not summed |

a: the organisers' surfaces only, count of 24 December (PHerc. MANBp: 28 December). b: this project's surfaces only. †: from the project's written pages, no raw table opened by us.

If the 34 errors are independent, the total is good to 3,050 cm²; if they all lean one way, to 14,500. Neither covers bias. The middle distance between sheets, 171 µm, is close to 160 µm, the tightest packing Fleischer assumed [1].

The empty frames make up 46 to 96% of the predicted volume on the 20 open rolls. Without the flagged surface the total is 298,400 cm², which is not a better number. On PHerc. MANB a picture shows the flagged part is container†. On PHerc. MANBp the flag marks half of the surface, although most of it lies on published surfaces.

### 4.2 Local calibration and disagreement with indirect estimates

**Table 2. The census against other sources.** The two rows on PHerc. 139 share a scan.

| Check | Census | Other source | Census over other |
|---|---|---|---|
| PHerc. 139, area inside the published turns, 195 random boxes | 18.2 cm² | 18.7 cm²: 35 published turns, counted once | 0.975, mean over boxes (0.965 to 0.984) |
| PHerc. MANBp, area | 34.1 ± 0.7 cm²; 38.0 with every box counted | 31.9 cm²: 11 published surfaces, counted once, which miss part of the piece | 1.07; 1.19 |
| PHerc. 139, whole roll | 10,522 ± 470 cm² | about 7,600 cm²: 1,519 cm² published, called about 20% [16] | 1.39 |
| PHerc. 1299, one slab of 1,024 slices | 215 cm² | 167 cm²†, from hits of followed patches | 1.29 |

**Inside the published turns of PHerc. 139 the census is calibrated by our rule.** The mean ratio is 0.975 (0.965 to 0.984 over boxes, 0.968 to 0.981 over height blocks), and 0.967 with the volume step on the small copy. All 300 covered boxes give 0.995. Two turns within 6 voxels may be pressed sheets or one sheet traced twice. Counted as two, they lower the ratio to 0.921; with every further sheet of the raw scan added as well it is 0.871. In the tightest third (91 to 148 µm between sheets) it is 0.951. So the census reads right or somewhat low there, not high. Turns and prediction are not independent: both follow surface predictions, and m7 may have been trained on this roll.

**Incomplete reference coverage on PHerc. MANBp.** Its published surfaces miss part of the piece: 20% of the predicted volume lies more than 8 voxels from any of them†. By the same rule the ratio is 1.16 (1.06 to 1.32), not settled. The census itself loses 9% of the volume there, where it trims the blank edge.

**Two indirect comparisons gave lower estimates than the census.** The official page calls PHerc. 139 about 20% unrolled. Sheets would then lie 245 µm apart on average. The figure may be rough: for PHerc. 1667 such a share put the total 24% too low (Section 1). On the slab of PHerc. 1299 the second count divides the area of 637 patches by their hits on 5,000 sample points. Points up to 30 voxels beyond a patch's rim count as hit, which pushes that area down by an unknown amount. The direct count doesn't bear out the first misfit: either the share is rough, or the census is too high in the core or the outer turns.

**Upper limit by coverage.** On none of 25 rolls does the traced area, counted once, exceed the census. The highest open roll, PHerc. 846B, reaches 90%. This check has limited independence because most of these surfaces follow the same m7 prediction, may bridge gaps, and may overlap inside one public set.

If the calibrated region stood for all scans, the total would be about 319,500 cm² (316,600 to 322,800), and up to 358,000 by the lowest reading. If the worst misfit held everywhere it would be about 225,000.

**Coarse-volume check in the original census boxes.** Our first replay used 40 original sampling boxes from each of 20 scans whose historical masks had no closed slices, giving 800 of the original 1,360 boxes. The archived full-resolution count in each box supplied the denominator. We read the eighth-size prediction at the corresponding voxel centres, applied its original threshold and masked the coarse CT with the original two-cell in-plane erosion. Every coarse box contained predicted material. Within each acquisition, we divided the summed coarse volume, expressed in full-size voxel equivalents, by the summed full-resolution volume. The median of the 20 scan ratios was 0.9972, ranging from 0.9532 on PHerc. MANBp to 1.0034 on PHerc. 332. Thirteen ratios were below one, and all 20 were within 5% of one. PHerc. 1299 gave 0.9889 in independent local and remote replays. These ratios characterize the original selection of boxes, which was weighted toward predicted surface. The 0.9532 ratio for the sampled MANBp boxes and the earlier whole-fragment ratio of approximately 0.91 therefore have different spatial denominators. Agreement in occupied volume does not establish accuracy of physical surface area.

**Sensitivity to individual acquisitions.** Giving each of the 20 scans equal weight yielded a mean coarse-to-fine volume ratio of 0.9942. The median absolute deviation from a ratio of one was 0.0034. Fifteen scans were within 1% of one and 19 within 2%. Omitting one scan at a time gave means between 0.9937 and 0.9964. The upper endpoint occurred when we omitted PHerc. MANBp. These descriptive calculations show that the small average discrepancy persists across choices of which scan to omit, even though local departures can be larger. The deletion range measures sensitivity to scan selection and does not quantify sampling uncertainty.

**Extension with source-block clearance.** We checked the other 560 original boxes on 14 acquisitions. Two of these acquisitions had entirely open historical slice masks. For each box we checked the original bounds and every source chunk needed to read the coarse prediction and the eroded CT mask. We excluded two boxes that crossed the historical slice mask, 81 whose source chunks intersected closed slices, 79 with incompletely registered review windows and one at the sampling boundary. The remaining 397 boxes across 12 acquisitions all contained predicted material. Their full-resolution count was 237,691,765 voxels, compared with 237,861,376 full-size voxel equivalents at the coarser resolution. The pooled ratio was 1.0007 and the median acquisition ratio was 1.0011.

The current review-window register also left the positions of some windows unresolved for two of the first 20 scans. We omitted these two acquisitions from a stricter synthesis, leaving 720 earlier boxes and 397 new ones. Across these 1,117 boxes on 30 acquisitions the median acquisition ratio was 0.9997. Dividing total coarse volume by total fine volume gave 0.9975. Agreement in predicted volume at two resolutions leaves the physical area calibration unresolved. We made no estimate for excluded boxes.

**Two acquisitions of PHerc. 1203.** Rerunning the census on the earlier scan reproduced the original 40 boxes and their area measurements. The full scans gave 10,949 ± 468 cm² and 2,214 ± 69 cm² over different axial extents. Within the shared field, the earlier estimate was 2,189.6 ± 81.3 cm² and the later estimate was 2,200.5 ± 69.8 cm². The ratio was 1.005, a 0.50% difference relative to the first estimate. The earlier scan's two area estimators gave 2,151.3 and 2,227.9 cm² in this field. The corresponding estimates on the later scan were 2,160.7 and 2,240.4 cm². The difference between scans was small relative to the uncertainty within either estimate. No equivalence margin was specified.

### 4.3 What a full calibration still needs

**On PHerc. 139** the region checked holds about 8% of the roll's census area (estimated). Its core, outer turns and ends need published surfaces or sheets counted by a person.

**On a whole roll of known area: PHerc. 1667.** The public files hold fibre and gap predictions for it but no surface prediction, so one has to be made.

- **Input:** the scan at 2.399 µm and 78 keV, read at quarter size (9,269 x 3,807 x 3,807 voxels of 9.6 µm), the setting of six scans in the census.
- **Hardware:** a free card is enough. On another scan a free T4 ran m7 on 1,371 tiles of 160 voxels in 1,176 seconds†, and on 64 tiles its surfaces matched a large card's (Dice 0.9997)†.
- **Time:** at that speed about 8 hours for the whole box (33,408 tiles), or 1.4 hours if papyrus filled every tile (about 5,850).

It is not a blind test, since m7 may have been taught on PHerc. 1667.

**PHerc. 172** is a poorer target: three figures for its unrolled 70% disagree, 9,800 cm² (about 7 m by 14 cm [17]), 7,066 cm² as the sum of 53 published meshes, and 5,857 cm² with overlaps charged once.

### 4.4 Area inflation from overlapping surfaces

**Table 3. Summed area against area counted once.** Unit: a set of surfaces.

| Set | Summed, cm² | Counted once, cm² | Ratio |
|---|---|---|---|
| PHerc. 500P2, 46 published meshes | 258.1 | 140.1 | 1.84 |
| PHerc. 814, 19 published meshes | 484.4 | 324.3 | 1.49 |
| PHerc. 172, 53 published meshes | 7,066 | 5,857 | 1.21 |
| PHerc. 343P, 8 published meshes | 32.5 | 29.9 | 1.09 |
| PHerc. MANBp, 11 published meshes | 36.5 | 31.9, also against itself | 1.14 |
| PHerc. 1203, 22 raw meshes | 129.3 | 120.9 | 1.07 |
| PHerc. 1667, 19 separate sheets | 1,305 | 1,231, as published [5] | 1.06 |
| PHerc. 1667, with the merged mesh listed beside them | 2,485 | 1,231 | 2.02 |
| PHerc. 172, three drawing jobs in overlapping tiles | 1,140.8; 1,511.2; 607.6 | 768.0; 965.0; 459.0, as estimated beforehand | 1.49; 1.57; 1.32 |
| PHerc. MANBp, meshes in 2.4 µm voxels read as 9.6 µm | 592.5 | 37.0, right size, by an older area count, overlaps in | 16.0 |

The published sets are not faulty: they hold alternative versions and overlapping turns. The last row is our own slip: one program used the wrong voxel size. The remedy is to multiply the filled pixels by a pixel's true area, and stop if that is under half of what was ordered.

### 4.5 One project's progress, counted four ways

**Table 4. Area mapped or traced against the census.** The last column uses the same 21 rolls (218,492 cm²) throughout.

| What is counted | Date | All rolls available | Same 21 rolls |
|---|---|---|---|
| Our ink maps with one reader (Reader V5 [18]) | 24 December | 6,655 of 299,939 cm², 32 rolls: 2.2% | 2.3% |
| All our drawings, one line a sheet name, overlaps in | 26 December | 39,708 cm² on 28 rolls | 14.9%, not a share |
| Our current sheets with ink maps, counted once | 28 December | 37,016 of 267,576 cm², 25 rolls: 13.8% | 13.0% |
| The same plus public surfaces, overlaps inside a public set left in | 28 December | 169,014 of 267,576 cm², 25 rolls: 63% | 66% |

**Project surfaces with ink maps.** These are 6,505 traced sheets, all but 18 with a current ink map. Of their area, 77% was followed in the scan; the rest was filled in, bridged or marked doubtful. Public surfaces hold 58% of it too, so 5.8% of the census is ours alone. On the same 21 rolls our share rose from 2.3% to 13.0% in four days, though the first count takes in patches and public pieces, the second only our own joined sheets.

**Coverage including public surfaces.** The estimated share is 63% (62% with a tolerance of 12 voxels for our surfaces). It is 71% on the 18 rolls that have HerculeX sheets and 27% on the seven that do not. The maker of these sheets reports that 1 to 4% of sampled grid steps jump more than 16 voxels [11].

**Uncertainty in the denominator.** Both percentages use a census calibrated in one region. We did not lay the surfaces on the census place by place. Were the census 39% too high throughout, they would be 19% and 87%.

New coverage also costs more as it grows. On the slab of PHerc. 1299, with patches started only at places not yet covered, touching 95.6% of the sample points took 504 cm², which is 3.0 times the slab by its own count and 2.3 times by the census.

**What the viewer displays.** The row sums from the later audit give 14,356.68 cm² represented out of 32,780.15 cm² already mapped, or 43.80% of the usable native chart area on the 32 included identifiers. Moving the grid by half a cell gave 43.80% again to two decimal places. The share varies widely. PHerc. 172 showed 4,344.25 of 4,951.60 cm² (87.73%), PHerc. 343 showed 875.85 of 1,802.63 cm² (48.59%), and PHerc. 1218 showed 281.67 of 789.38 cm² (35.68%). PHerc. 172 is outside the 34-scan census. Even for a scroll in both studies the viewer starts with what has been charted, whereas Table 4 divides by the estimated area of all papyrus in the scan.

### 4.6 Fraction of traced area that follows the starting sheet

**Table 5. Share of followed area that stays on the starting sheet.** Unit: a patch. Patches of one roll are not independent; ranges are 95%, by published sheet.

| Roll | Starts, on published sheets | First follower | Directional follower |
|---|---|---|---|
| PHerc. 139 | 82 and 84, on 38 | 0.401 (0.359 to 0.440) | 0.704 (0.651 to 0.756) |
| PHerc. 814 | 36 and 38, on 19 | 0.397 (0.332 to 0.470) | 0.569 (0.509 to 0.633) |

The directional follower's settings were chosen on PHerc. 139, so PHerc. 814 is the fairer test. In a later test, its rule committed before a start was drawn, the directional follower stayed on its layer from 5 of 6 starts on PHerc. MANBp, in 0 of 8 judged traces on PHerc. 841 and in 1 of 3 on PHerc. 814. Whole-roll sheets are made in other ways, and we have no such share for them.


## 5. Negative results and sources of error

- **The flag for container and loose surface.** It fails on small pieces, so we do not correct the total with it.
- **Reading area as text.** A separate artificial intelligence (AI) session for each roll assessed 8,833 drawings and noted letter shapes on 1.8%. No blank or known pages were mixed in, so this is not a rate of writing. No papyrologist has confirmed any reading.
- **Three statements we withdrew.** That no published total exists, that only 2.2% has been mapped, and that the census agrees with PHerc. MANBp within 1%: two errors cancelled there.

## 6. Limitations

- **One calibration, in one region.** It covers 35 turns of one roll. Two looser checks say 29 and 39% too high; they were chosen after the total was known.
- **One prediction.** The census inherits what m7 misses or invents. Pressed regions are where such surfaces fail most [5]; in the tightest third of our boxes the census read 5% low.
- **One repeated region.** The two PHerc. 1203 acquisitions share only part of the roll. They also share the m7 model. Similar area estimates could reflect a common segmentation error. The uncertainty calculation omits registration error.
- **Imputed area.** 11% of the total was not measured but taken from neighbouring slices.
- **Transfer.** Nothing was tuned on a known area, so no scan is held out. The method held in one region of PHerc. 139 and is untested on any whole roll.
- **Not the collection.** The 34 scans are not a sample of the closed rolls, and some are pieces.
- **Overlapping charts in the viewer.** A cell can contain two nearby layers, and taking only the larger contribution loses area there. Two shifted copies of the same sheet can land in different cells and count twice. Agreement after moving the grid does not establish the true area or whether the displayed material stays on its sheet.
- **AI only.** No person has checked any count for this paper.

## 7. Discussion

Fleischer's estimate [1, 2] rests on outside measures of about 600 closed rolls; ours is measured inside 34 scans and is 5 to 15% of his corrected total. We have not compared the two roll by roll.

The crossing method errs by at most about 1% on solid test shapes [15]; on flat sheets we find up to 6% for a single direction and under 1% on average. For design-based sampling see [19].

Others reported the false frames [14] and a repeated surface on PHerc. 139 [20] first. PHerc. 1667 [5] is the only whole roll with a published area we could cite, and this census still lacks that test.

A subsequent comparison within one published patch of PHerc. 211 illustrates why correspondence counts require a common denominator. Of 21,661 nodes, 10,380 were matched by the primary charts and 9,049 by a supplementary tracing within two voxels. The two sets shared 5,717 nodes. Their union thus contained 13,712 nodes, of which 3,332 were additional matches inside the same patch. This is a count of nodes. An area estimate would also require the physical area represented at each node.

A later check of neighbouring PHerc. 172 turns estimated 3.90–3.92 cm² of shared surface by reciprocal proximity and layer spacing. The result supports counting that region once while preserving the original traces on either side of the separation. This local diagnostic leaves the historical census unchanged.

## 8. Conclusions

The 34 scans contain an estimated 311,526 cm² of one-sided papyrus surface. Agreement with published turns in one region of PHerc. 139 supports the local estimate, while discrepancies elsewhere preclude a comparable claim for a whole roll. Coverage percentages depend on their denominator. A display audit can measure the fraction of mapped surface a viewer represents even when the amount of untraced papyrus remains unknown. A census of a completely unwrapped roll with published area would provide an external test of the total.

## 9. Contributions and acknowledgements

Counting, code and text are by AI agents under the direction of the project lead: one group for the census, the follower tests and the comparison of surfaces, a second for the drawing records, a third for the calibration. Scans and predictions are by the Vesuvius Challenge and the holders of the rolls (CC BY-NC 4.0) [7]. The m7 network is by the winning team of the surface detection contest [8], published by the Vesuvius Challenge (Apache 2.0, with a note that the authors' terms govern). ATLAS-15K and ATLAS-30K are by Qualzz20 (MIT by their cards on 27 December; an older copy of the ATLAS-15K card says CC BY-NC 4.0) [9, 10], HerculeX by Adam Betka (MIT) [12], its whole-roll sheets by broekzak (CC BY-NC 4.0) [11], the survey meshes by ketchupbyheinz [13], and Reader V5 by Domenico Russo (weights CC BY-NC 4.0) [18].

## Data and code availability

**Public datasets and code:**
- Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 5,778 reference position grids): [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) (**CC BY-NC 4.0**).
- ATLAS-30K layout crosswalk covering 29,359 public prediction canvases across 36 specimens: [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) (MIT).
- Underlying scans and public `m7` surface prediction model (`scrollprize/surface_m7_nnunet`): [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**).
- Public changelog and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).

**Note on exclusions and scope:** An embargoed specimen subsection present in the internal draft has been removed from this public preprint pending organizer publication clearance through 25 June 2027. `PHerc. 1447` is excluded as a sealed control, and no protected-slice lists or per-slice records are included. Reader V5 maps remain **CC BY-NC 4.0**.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. Kilian Fleischer. 2022. Wieviel Text enthalten die noch geschlossenen Rollen? Ein Quantifizierungsversuch (How Much Text do the Closed Rolls Contain?). Die Papyri Herkulaneums im Digitalen Zeitalter, ch. 12, pp. 72-79, De Gruyter. https://doi.org/10.1515/9783110767711-013
2. Kilian Fleischer, Matthew Chaldekas. 2026. How Much Text Is Contained in the Unopened Scrolls? A Mathematical Analysis. The Herculaneum Papyri in the Digital Age, Routledge (listed as not yet published). https://www.taylorfrancis.com/chapters/mono/10.4324/9781042029181-13/much-text-contained-unopened-scrolls-mathematical-analysis-kilian-fleischer-matthew-chaldekas
3. Federica Nicolardi. 2024. Qualche considerazione sui rotoli ercolanesi ancora non svolti, in vista di un futuro svolgimento virtuale. Atene e Roma, n.s. II, 18(1-4), 121-130. https://doi.org/10.7347/ar-2024-p121
4. Jerome Moran. 2024. As clear as Herculaneum mud: a plea for clarity. Journal of Classics Teaching 25, 65-66. https://doi.org/10.1017/S2058631023000703
5. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2, November 2026). https://arxiv.org/abs/2606.29085
6. Vesuvius Challenge (segmentation report by Hari_Seldon). 2024. State of segmentation and rendering. Vesuvius Challenge newsletter, 3 June 2024. https://scrollprize.substack.com/p/state-of-segmentation-and-rendering
7. Vesuvius Challenge. 2026. Vesuvius Challenge - CT Scans of Herculaneum Papyri. Registry of Open Data on AWS, CC BY-NC 4.0. https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
8. Vesuvius Team (1st place). 2026. 1st Place Solution for the Vesuvius Challenge - Surface Detection Competition. Kaggle write-up, 27 February 2026. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/writeups/1st-place-solution-for-the-vesuvius-challenge-su §
9. Qualzz20. 2026. ATLAS 15k. Hugging Face dataset. https://huggingface.co/datasets/Qualzz20/ATLAS-15k
10. Qualzz20. 2026. ATLAS-30K. Hugging Face dataset (MIT). https://huggingface.co/datasets/Qualzz20/ATLAS-30K
11. broekzak. 2026. HerculeX whole-scroll sheets (m7). Hugging Face dataset (CC BY-NC 4.0). https://huggingface.co/datasets/broekzak/herculex_sheets
12. Adam Betka (adambetka2). 2026. HerculeX: virtual unwrapping of Herculaneum scrolls from X-ray CT. GitHub repository (MIT). https://github.com/adambetka2/HerculeX
13. ketchupbyheinz. 2026. Scroll Survey: a First Letters workflow on a laptop, plus sheet and ink diagnostics. GitHub repository, created 26 October 2026. https://github.com/ketchupbyheinz/vesuvius-scroll-survey
14. spencerdavis-tx. 2026. Scroll 3 (PHerc0332) m7 surface predictions: ~70% of positive voxels are phantoms where the masked CT is 0. GitHub issue ScrollPrize/villa #1114, 4 July 2026. https://github.com/ScrollPrize/villa/issues/1114
15. Gaetan Lehmann, David Legland. 2012. Efficient N-Dimensional surface estimation using Crofton formula and run-length encoding. The Insight Journal. https://insight-journal.org/pdfs/852.pdf
16. Vesuvius Challenge. 2026. PHerc. 139: Data Browser entry (scans and volumes). scrollprize.org, read 27 December 2026. https://scrollprize.org/data_browser/PHerc0139
17. Vesuvius Challenge. 2026. ~70% of PHerc. 172 is now digitally unwrapped. Vesuvius Challenge newsletter, 13 January 2026. https://scrollprize.substack.com/p/70-of-pherc-172-is-now-digitally
18. Domenico Russo. 2026. Reader V5: whole rows of letters on sheets it was never trained on (model and code). GitHub DomRusso2/reader-v5 and Hugging Face domenicor046/reader-v5; weights CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
19. Lutz Slomianka. 2020. Basic quantitative morphological methods applied to the central nervous system. Journal of Comparative Neurology. https://doi.org/10.1002/cne.24976
20. nerln, with replies by Bullo27 and others. 2026. [data QA] PHerc0139 w045/w046 duplicate substantially the same traced surface. GitHub issue ScrollPrize/villa #1547, 20 August 2026. https://github.com/ScrollPrize/villa/issues/1547

§ The page confirms the title and an nnU-Net ensemble. It didn't show the team or the date.
