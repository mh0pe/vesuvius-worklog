# Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/06-identifying-written-face-from-ct-fibres-and-gaps.tex) · [PDF](pdf/06-identifying-written-face-from-ct-fibres-and-gaps.pdf)*

## Abstract

The orientation of a traced papyrus surface determines which face an ink reader sees. We evaluated two signs in raw X-ray computed tomography, the direction of the fibres and the dark gap adjacent to a face. On the prespecified test roll, PHerc. 814, the fibre sign identified the inner face on 345 of 369 classifiable pieces (93.5%). The gap sign identified the reference face in all 43 pieces with known side. We then displaced reconstructed traces within 200 pieces from two rolls. At the sheet centre, the gap sign gave a clear assignment on 62 pieces and was correct on 44. At the opposite face, it was wrong on 131 of 138 classifiable pieces. Only 61 of 200 pieces yielded a fibre assignment at the centre, below the required half, although 56 of those 61 assignments pointed inward. Repeating the displacement on the original meshes at the same 200 locations increased centre coverage from 30.5% to 59.5%. Fibres pointed inward on 118 of 119 classifiable pieces. Across all three placements, 103 of the 200 pieces yielded a consistent, clear fibre assignment. The HerculeX face classifier agreed on 41 of 42 jointly classified pieces. In a separate reader experiment, 442 of 3,393 observations separated the predicted focal positions by more than two voxels, but none met the local intensity-polarity check. Fibres can orient selected pieces with visible structure. Gap measurements primarily indicate which face lies next to the trace, and model-derived face estimates still lack independent physical validation.

**Keywords** · papyrus, fibre orientation, computed tomography, face identification, negative controls

## 1. Introduction

A papyrus sheet has two crossed layers of fibre strips. In a normally wound roll the text lies on the inside and runs parallel to the fibres [1, 2]. We call fibres parallel to the winding *level* and those parallel to the roll axis *upright*. Computed tomography (CT) studies of the Herculaneum rolls use this convention to identify the inner face [3, 4], with upright fibres on the back [5]. The Vesuvius Challenge defines the recto as the inward face with horizontal fibres [6] and uses that face as the target for surface segmentation [7].

An ink reader takes a stack of layers around a traced surface, and their order decides which face it sees. A wrong face gives a map of the back, and can mirror the letters.

Public tools already name the side. HerculeX picks the written face from fibre direction in the CT, without an ink model [8]. Another tool moves surfaces to the edge between papyrus and air that faces the axis, and refuses where the CT contradicts it [9]. We found no published accuracy for either. One participant found no signal in fibre orientation for telling the two layers apart [10].

We tested agreement between two raw-scan measures, assessed each against independent information on side where available, and displaced the trace within the same sheet to distinguish sensitivity to fibre orientation from sensitivity to trace placement.

## 2. Data

**Scans.** All are public Vesuvius Challenge volumes [11]. Pieces of 17 rolls were read at 8.64 to 9.37 µm (113 or 116 keV). PHerc. 332, 1299, MAN5 and MANB were scanned at 2.4 µm (78 keV) and read at 9.6 µm. PHerc. 1451 has both scans: its ready-made pieces lie in the one at 8.64 µm, our own cuts in the one at 2.4 µm. PHerc. 500P2, a flat stack of layers and not a roll, was read at 9.36 µm (113 keV).

**Ready-made pieces.** Small traced surfaces from the public set ATLAS-30K [12]. Their maker calls them recto surface patches and first chose pieces with at least three large fibre traces, so they are no neutral sample for either sign. We read every piece on most rolls and a sample on MANB (249 of 5,465†), PHerc. 800 (256 of 5,101†) and 343 (253 of 505†).

**Own cuts.** 1,313 cuts about 2 cm across and 389 wider surfaces on 27 rolls, six of them kept out of tuning. They follow the public surface prediction, which comes from a network by the first-place team of the organisers' contest [7]. Its target is the written side. The contest doesn't name its rolls, so any roll here may have taught it. "Without an ink model" does not mean without any network.

**Stored faces.** Every piece has two faces, stored as `fwd` and `rev`. The names are arbitrary for ready-made pieces; for our own cuts `rev` is meant to be the inner face.

**Answer keys.** PHerc. 841 and 814 have published writing on the inner face, so that face is the key for all their pieces. PHerc. 500P2 and 332 have published surfaces whose rows and columns fix the side from which the text is read. No ink map of these two enters the key. The relation of rows and columns to the written side was calibrated on 20 places with known ink on 841 and 814.

**Tuning.** Both limits were set on PHerc. 841. PHerc. 814 was the planned test of the fibre sign.

## 3. Methods

**Gap sign.** The raw scan is sampled along the surface normal from 20 voxels below the trace to 20 above. The sign is the mean brightness 2, 4 and 6 voxels out on one side less the same on the other, over the mean brightness. The darker side is named as written. The limit is .05.

**Fibre sign.** Each depth is divided into tiles of about 0.35 mm. In a tile we take the log ratio of the brightness gradient's energy along the roll's axis to that along the winding, a simple form of the structure tensor method [13]. High values mean level fibres. The sheet is found anew in every tile: its brightest depth within 4 voxels of the trace, then the darkest depth 3 to 14 voxels to each side. Tiles without two visible gaps, or with a sheet thinner than 8 or thicker than 26 voxels, are dropped. The sign is the median, over at least four tiles, of the ratio in one outer third of the sheet less that in the other. The limit is .3.

**Initial classification rule.** A piece receives a side assignment when at least one measure exceeds its threshold and the measures do not disagree. The classification does not use the position of the roll axis.

**Later rules.** The final table adds a third sign (how fibre direction changes with depth against brightness), a vote of settled neighbours within 9 mm on the same sheet, and a rule for the roll's outside, where a gap in front of the outer face counts for nothing.

**Second gap measure.** The 43 known pieces are own cuts, measured with an earlier form of the gap sign. For each face it takes papyrus 9 to 38 µm behind the trace less the gap 28 to 56 µm in front, over the mean, in cells of 0.15 mm. The face with the larger value is named. No piece stays open.

**Estimating the roll axis.** For each roll a straight line with four free numbers is fitted so that most settled pieces face it. We count settled pieces whose written face looks clearly toward or away from it (cosine above .5).

**Trace-displacement experiment.** We drew 100 ready-made pieces each of PHerc. 814 and 841 at random, and took the known pieces of PHerc. 500P2 and 332 (41 of 43 could be followed). The original displacement experiment lacked the ready-made meshes and followed the public surface prediction again at each place. The sheet's faces are the depths at which the raw brightness reaches half way from gap to papyrus, in tiles of 0.37 mm, fitted smoothly over the piece. We set the trace at the middle between them, then 2 voxels inside the face further from it, and measured both signs with their old limits. A sign holds if, at the middle, at least 90% of the clear pieces are right, the exact 95% range stays above 80% and at least half of all pieces are clear.

**Matched mesh comparison.** We repeated the displacement calculation on the original ATLAS-30K grids for the same 100 draws per roll. The masks, coordinates and normals came from the published grids. We oriented the normals outward by their median projection onto the radius from the estimated roll axis. The original thresholds and displacement rule stayed fixed. A pilot and an interrupted extension are subsets of these observations. We counted each draw once. The mesh comparison was a follow-up to the registered test.

**Comparison with public software.** We sampled 31 planes at one-voxel intervals along those normals for the HerculeX face classifier [8]. Its minimum field width and height are both 160 pixels. We retained abstentions and reversed the depth order to check the coding. A synthetic sheet with horizontal fibres at lower indices returned the label “far”. Reversing the sheet returned “near”, and a uniform stack produced no assignment. We therefore coded “far” as inward for our array order. The direction of increasing row index was closer to the scanner axis than that of increasing column index on all 200 grids.

We also ran the sheetcheck P0 analysis [10] on native CT, using the same grids, outward normals and estimated roll axes. For each piece, six neighbourhoods supplied 240 normal profiles spanning ±90 µm. We used the smallest eigenvector of the local structure tensor to estimate fibre orientation. We took the absolute difference between the two median angles beyond 20 µm on opposite sides of the trace. The published threshold of 25° tests angular contrast. It does not assign a written face.

**What was fixed, and when.** Times (UTC, 24 December 2026) are those written in the rule files, which entered version control later.
- 03:14: the earlier gap form had named the known side at 20 of 20 places on 841 and 814.
- 08:06: fibre rule, usable if level fibres lay on the inner side on 80 of 100 pieces of 841. The first form gave 61†.
- 08:10: windows changed after that failure. New marks for PHerc. 814, not yet looked at for fibres: 80% of all pieces and 90% of clear ones.
- 08:32: both signs joined with limits .05 and .3, after 841, 814 and one of the six rolls kept out of tuning, before any other roll.
- Later: the third sign, after the known rolls had been seen; the neighbours' vote and the outside rule, after all had.
- 28 December, 01:56: the rule for the moved trace, before any scan data were read for it.

The fibre rule was fixed before testing PHerc. 814. Earlier gap measurements had already used that roll.

**Directional reader.** A later experiment used 55 real fields, each 21 layers deep. None had an independently labelled written face. The directional model learned the side on these fields from V5's scores in the two layer orders. A separate physical check asked whether V5 placed its focus near different faces when the sampling window moved. Two models trained on simulated sheets had to agree on the two endpoints of a sheet to within two voxels. The CT envelope supplied their inner and outer ordering.

**Statistical analysis.** The observation is a surface piece. Pieces from the same roll share papyrus and scan conditions, so piece-level Wilson intervals understate uncertainty. For the main agreement estimate, we also resampled whole rolls 20,000 times. The roll-level interval, kappa and sensitivity to alternative thresholds were calculated after inspection of the results.

## 4. Results

### 4.1 Agreement between the fibre and gap measures

**Table 1.** Ready-made pieces by roll. "First" uses the two signs only, "final" all rules. The last column is partly circular (section 4.3). The first 13 rolls are those in our repository; the other eight were run with the same programs and limits.

| PHerc. | Voxel, µm | Pieces | Settled, first | Settled, final | Both clear, same face (%) | Written face `fwd`/`rev` | Faces fitted middle |
|---|---|---|---|---|---|---|---|
| 332 | 2.4* | 97 | 89 | 91 | 14/17 (82.4) | 84/7 | 90/91 |
| 343 | 8.64 | 253 | 194 | 213 | 55/62 (88.7) | 184/29 | 207/213 |
| 814 | 9.36 | 518 | 448 | 495 | 305/317 (96.2) | 153/342 | 477/478 |
| 841 | 9.37 | 540 | 458 | 508 | 197/202 (97.5) | 243/265 | 506/508 |
| 846A | 9.36 | 90 | 79 | 77 | 28/34 (82.4) | 32/45 | 70/77 |
| 846B | 9.36 | 122 | 112 | 116 | 68/70 (97.1) | 116/0 | 116/116 |
| 1203 | 9.36 | 358 | 266 | 309 | 110/119 (92.4) | 290/19 | 268/276 |
| 1218 | 8.64 | 448 | 312 | 397 | 108/118 (91.5) | 40/357 | 347/362 |
| 1299 | 2.4* | 137 | 120 | 129 | 81/85 (95.3) | 42/87 | 82/82 |
| 1451 | 8.64 | 140 | 123 | 136 | 41/42 (97.6) | 97/39 | 135/135 |
| 1545 | 9.36 | 321 | 219 | 303 | 95/98 (96.9) | 7/296 | 302/303 |
| MAN5 | 2.4* | 120 | 109 | 111 | 45/45 (100) | 70/41 | 71/105 |
| MANB | 2.4* | 249 | 228 | 226 | 126/133 (94.7) | 128/98 | 111/116 |
| **First 13** | | 3,393 | 2,757 | 3,111 | **1,273/1,342 (94.9)** | 1,486/1,625 | 2,782/2,862 |
| 125 | 9.36 | 601 | 339 | 458 | 70/78 (89.7) | 75/383 | 383/458 |
| 191 | 9.36 | 236 | 170 | 213 | 69/74 (93.2) | 111/102 | 203/204 |
| 257 | 9.36 | 266 | 154 | 209 | 31/34 (91.2) | 202/7 | 202/209 |
| 268 | 8.64 | 125 | 95 | 112 | 48/49 (98.0) | 100/12 | 98/107 |
| 358 | 9.36 | 86 | 73 | 81 | 36/36 (100) | 62/19 | 81/81 |
| 800 | 8.64 | 256 | 191 | 203 | 83/86 (96.5) | 118/85 | 154/169 |
| 813 | 9.36 | 88 | 65 | 66 | 5/7 (71.4) | 45/21 | 49/51 |
| 826 | 9.36 | 38 | 27 | 27 | 3/6 (50.0) | 24/3 | 24/27 |
| **Eight more** | | 1,696 | 1,114 | 1,369 | **345/370 (93.2)** | 737/632 | 1,194/1,306 |

\* Read at 9.6 µm. † marks, throughout, a figure that stands only in a written report of the project. All our other counts were redone from the raw tables.

On the first 13 rolls the signs agree on 94.9% (93.5 to 95.9 by piece, 92.8 to 96.2 by roll). Single rolls range from 82.4 to 100%. On all 21 rolls it is 1,618 of 1,712 (94.5%), and on six more, kept out of all tuning, 704 of 717.

By stored face the two answers are about equally common, chance alone would give 50%, and kappa is .90.

The two signs share information about trace placement. When the trace was moved to the opposite face, the signs agreed on only 3 of the 47 pieces on which both gave a clear result (section 4.4).

The agreement covers 40% of the pieces. Of the rest, 1,111 have a clear gap alone, 373 clear fibres alone and 567 neither. Agreement grows with the limits: 79.9% with none, 89.7% at half the limits, 98.0% (527 of 538) at .1 and .5.

### 4.2 Accuracy against reference face assignments

**Table 2.** Tests against a known side.

| Sign | PHerc. | Key | Stored as | Right | 95% range by piece |
|---|---|---|---|---|---|
| Gap, second measure | 500P2 | published surfaces | `fwd` | 28/28 | |
| Gap, second measure | 500P2 | published surfaces | `rev` | 7/7 | |
| Gap, second measure | 332 | published surfaces | `rev` | 8/8 | |
| Sum of these | | | both | 43/43 | 91.8 to 100 |
| **Fibres** | 814 (planned test) | inner face | both | **345/369 (93.5)** | 90.5 to 95.6 |
| Gap | 814 | inner face | both | 374/408 (91.7) | 88.6 to 94.0 |
| Fibres | 841 (limits set here) | inner face | both | 219/226 (96.9) | 93.7 to 98.5 |
| Gap | 841 (limits set here) | inner face | both | 425/439 (96.8) | 94.7 to 98.1 |

A rule that always said `rev` would score 15 of the 43. The written faces of all 35 pieces of 500P2 look the same way in the scanner†, so the key holds one fact for them.

The fibre sign met both prespecified criteria on PHerc. 814. Level fibres lay on the inner third of 455 of 518 pieces (87.8%, threshold 80%) and on 93.5% of pieces with a clear fibre assignment (threshold 90%). Here the inner face is defined by the earlier estimates of roll axes, which are subject to error.

On rolls, a rule that always names the inner face would be right on every known piece. The fibre test has value because the sign isn't told where the middle is.

### 4.3 Dependence between side assignments and their reference

**Table 3.** Reference assumptions and sources of dependence for each comparison.

| Count | What weakens it |
|---|---|
| 1,273 of 1,342 agree | Fitted to nothing, but the gap sign names the side on which the trace was laid: 3 of 47 agree once it is moved |
| 43 of 43 | The trace came from a network meant to find the written side; moved to the other face, the gap sign is wrong on 27 of 28 |
| 345 of 369 on 814 | "Inner" stands for "written" |
| 219 of 226 and 425 of 439 on 841 | Limits set on this roll |
| 2,782 of 2,862 face the middle (97.2%) | Middle fitted to the same settled pieces |
| 3,111 of 3,393 settled (91.7%) | 259 rest on neighbours, 214 on the third sign alone |

The middle has four free numbers a roll against 77 to 508 settled pieces, so it cannot fit every answer: on MAN5 only 71 of 105 pieces face it. Against the plain middle of the scan, with nothing fitted, 100% of the settled pieces of PHerc. 358, 99% of 846B and 89% of 268 face inward†.

### 4.4 The gap sign names the face the trace lies against

On the 43 known pieces the second gap measure was positive for the written face 43 times and negative for the other face 42 times. So the traces lie against the written face. That is what a network taught on the recto should do [7], and the ready-made pieces are recto patches by their maker's word [12]. PHerc. 500P2 is among the training samples of the organisers' surface model [6]. The side may have been chosen before we measured.

We therefore moved the trace (Table 4). The followed traces lay 1.8 voxels off the middle of a sheet about 8 voxels thick (medians), nearer the written face on 183 of 200 pieces.

**Table 4.** Both signs with the trace moved. "As followed" is the trace before the move. Range: exact 95%, by piece.

| Sign | Trace at | 814 and 841: clear | Right | Range | 500P2 and 332: clear | Right |
|---|---|---|---|---|---|---|
| Gap | as followed | 148/200 | 144 (97.3%) | 93.2 to 99.3 | 38/41 | 38 |
| Gap | middle | 62/200 | 44 (71.0%) | 58.1 to 81.8 | 19/41 | 15 |
| Gap | other face | 138/200 | 7 (5.1%) | 2.1 to 10.2 | 28/41 | 1 |
| Fibres | as followed | 58/200 | 54 (93.1%) | 83.3 to 98.1 | 2/41 | 1 |
| Fibres | middle | 61/200 | 56 (91.8%) | 81.9 to 97.3 | 1/41 | 1 |
| Fibres | other face | 54/200 | 52 (96.3%) | 87.3 to 99.5 | 0/41 | 0 |

**Sensitivity of the gap sign to displacement.** With the trace just inside either face it named that face on 305 of 306 clear pieces of the two rolls. The second gap measure went from 41 of 41 right to 24 in the middle and 1 at the other face. So 43 of 43 says that the traces lie on the written side, and nothing more.

**Stability and coverage of the fibre sign.** Pieces clear at both places kept their side on 50 of 50 in the middle and 45 of 45 at the other face. Part of this is built in, because the sign finds the sheet's edges anew. In the middle its share right and its range pass; the third condition fails, with 61 of 200 clear where half were asked. The historical table gave 115 clear fibre assignments on the same 200 pieces, of which 114 pointed inward. That table used the original study’s sampling implementation. The matched calculation below uses the displacement code for both sets of traces.

**Original meshes at the same locations.** At the sheet centre, 54 pieces yielded a fibre assignment with both traces, 65 only on the original mesh, seven only on the reconstructed trace and 74 with neither. The net increase in coverage was 29 percentage points. Of the 119 assignments on the original meshes, 118 pointed inward (99.2%, exact piece-level 95% interval 95.4–100.0%, rounded). The pooled follow-up met all three numerical criteria. Coverage differed substantially between rolls, with 76 of 100 clear on PHerc. 814 and 43 of 100 on PHerc. 841. The two rolls provide little information about variation between manuscripts.

**Table 5.** Displacement on the original meshes. Each column gives inward assignments divided by clear assignments. Each measurement was attempted on 200 pieces. The reference is the estimated roll interior.

| Sign | Original position | Sheet centre | Farther face |
|---|---|---|---|
| Gap | 157/162 | 56/72 | 21/132 |
| Fibre | 121/122 | 118/119 | 115/115 |

Among the 108 pieces with a clear fibre assignment both initially and at the farther face, all 108 retained the same direction. The corresponding gap comparison also had 108 eligible pieces, of which 96 changed direction. These are separately selected subsets.

Including the centre placement makes the cost of requiring a stable assignment explicit. Of all 200 pieces, 103 had a clear fibre sign at all three placements and all 103 retained their direction. Coverage differed sharply between rolls, with 67 of 100 on PHerc. 814 and 36 of 100 on PHerc. 841. A further 67 of the 200 never gave a clear fibre sign. For the gap, 36 pieces were classifiable at every placement and only ten retained their direction.

**Comparison of methods.** Only 69 fields met the minimum dimensions for HerculeX. It assigned 57 inward and two outward, abstaining on ten eligible fields. Reversing the stack exchanged the labels on every classified piece. Of the 42 pieces also classified by our fibre sign at the original position, the two methods agreed on 41. Both use the same CT and a related orientation contrast. Their agreement cannot establish writing direction independently.

The sheetcheck median angular contrast across the 200 pieces was 12.6°. Its threshold was reached by 23 of 100 pieces on PHerc. 814 and 15 of 100 on PHerc. 841. Only 24 of the 122 pieces with a clear fibre sign reached that threshold. The measurements differ both in how they locate the two plies and in how they combine local directions.

**Additional roll.** We selected one 160 × 160 field near the centre of each supported public grid on turns 52–63 of PHerc. 172. We sampled native CT at 7.91 µm and used the centre of the nonzero scan mask in a coarse axial section as a provisional roll centre. On the original grids all seven clear gap assignments and three of four clear fibre assignments pointed inward. Across all three placements, two of the 12 fields retained a clear fibre sign in the same direction. None had a clear gap sign throughout. The fields were selected geometrically. We did not establish that they contain the known writing on this manuscript, so these observations measure coverage only.

Two counts were made after the fact. On the first 13 rolls, 319 settled pieces with clear fibres and no clear gap look plainly toward or away from the fitted middle; the fibres name the face toward it on 300. On 12 rolls the gap names the face away from it on 34 pieces with clear fibres; the fibres name the other face on 23 (9 of 10 on 814 and 841).

The agreement on 1,273 of 1,342 pieces therefore measures how often fibre orientation is consistent with the face adjacent to the trace.

### 4.5 Neighbours, and what changed

Of 73 wider surfaces settled without the pieces that lie on them, 72 name the side of the majority of those pieces.

The signs corrected our older table of roll middles. On PHerc. 358 and 268 the written face is the one it called outer on 62 of 81 and 85 of 112 settled pieces.

### 4.6 Can an ink reader name the face independently?

The physical check reread 550 centres in both layer orders on PHerc. 172 and 343. Of 3,393 fully measured observations across repeated windows, 1,069 gave an inner score above .50 and an outer score below .50 in the specified orders. Both signed focal positions fell within two voxels of their assigned endpoints in 674 observations. The two foci were more than two voxels apart in 442. Swapping the orders, or using the same order at both ends, gave zero such separations. Requiring the local change in CT brightness to have the expected sign left zero eligible observations.

The 442 results specify where to sample if the proposed orientation is correct. Repeated windows can contain the same papyrus, and brightness did not establish the assigned face in any of them. An independent test would need face labels assigned without V5, including pieces where the written face is known and nearby blank places on the same layer. The moved-trace and held-roll results above remain the tests of the fibre rule.

## 5. Negative results and sources of error

- **Both signs on a moved trace.** On 814 and 841 the gap missed all three conditions, the fibres the last one (section 4.4).
- **Fixed windows for the fibres,** 3 to 12 voxels to each side of the trace: 61 of 100 on 54 pieces of PHerc. 841†.
- **The outer skin.** On the outermost turn the open air counts as a very large gap. Of 290 own cuts near it the gap named the outer face on 181†. On ready-made pieces it named the outward face on 46 of 244, the fibres on 10 of 178†.
- **Pressed sheets.** Our own cuts run through pressed areas. The gap was clear on 648 of 1,313 and the fibre sign on only 30. Of the 23 of these that look plainly toward or away from the fitted middle, it named the face toward it on 17.
- **Fibres in one fine scan.** On PHerc. 332 the fibre sign was clear on 18 of 97 pieces and none of 65 own cuts, and on none of 41 own cuts of PHerc. 1451.
- **A third sign without the gap.** On own cuts, two further fibre tests could settle a side when the gap was silent. They agreed with the roll's middle 22 times and disagreed 19 times†, and were withdrawn.
- **Ink as a sign of the side.** On PHerc. 332 an ink model split 22 to 15 between the faces†; the published surfaces give one side at all 10 places nearby.

## 6. Limitations

- **The opposite answer isn't shown.** On rolls no known piece is written on the outer face. On the flat stack the gap sign repeats the side of the trace, and the fibres are clear on 1 of 34 pieces.
- **The fibre sign was tested on pieces chosen for their fibres, on their maker's meshes.** On other traces it is clear on about half as many pieces or fewer (sections 4.4 and 5).
- **A convention stands behind the fibre sign.** Text on the back of a Herculaneum roll exists [14]; there the sign would name the other side.
- **One planned test on an untuned roll.** The fibre sign held on PHerc. 814. For 18 other rolls we have only its agreement with the side of the trace, and the fitted middle.
- **Nobody has marked fibre direction by eye.** Programs and artificial intelligence (AI) agents made all judgments.
- **The final settled share is not a pure test.** Three rules came after rolls had been seen. The two signs alone settle 81.3%.
- **Rolls and scale.** On PHerc. 813 and 826 the signs agree on only 5 of 7 and 3 of 6 pieces. Everything was read at 8.6 to 9.6 µm.

## 7. Discussion

The rule is old [1, 2], and CT papers rely on it [3, 4, 5]. HerculeX already reads it from the scan by fibre direction [8]; we did not check since when. The tool that uses the air gap [9] appeared one day before our limits were written.

The closest accuracy we found is for the rule that writing faces the axis: its author reports an answer on 62 of 159 pages and agreement with an ink reader on 61 [15].

The low rate of large angular changes in the sheetcheck comparison helps explain why a previous investigation found little separation [10]. A median angle on each side of the trace can obscure local contrasts that persist when the two edges are found tile by tile. The present comparison cannot isolate this explanation from the effects of voxel size or depth range.

A new public label set holds votes on the written side at single points [16]. Reading the layers in reverse with an ink model also helps to find the written side [17].

Later CT checks on PHerc. 800 found a boundary connecting the proposed anchors under 16 of 16 parameter settings. No connected component restricted to isolated faces spanned both anchors at any of nine offsets. Agreement about a boundary can therefore coexist with uncertainty about sheet identity. These probes have no independent writing-side labels and are separate from our matched sign comparison.

## 8. Conclusions

Fibre direction identified the inner face on 345 of 369 classifiable pieces of the prespecified test roll. When the trace moved to the sheet centre in two rolls, fibre orientation remained consistent where it could be measured, but only 61 of 200 pieces yielded an assignment. The gap measure generally identified the face nearest the trace. At the same locations the original meshes yielded 119 centre assignments, nearly twice as many as the reconstructed traces. A blinded reader should now check the fibre directions, including a registered case of writing on an outer face.

## 9. Contributions and acknowledgements

AI agents under the direction of the project lead designed, ran and wrote up the tests. Separate groups built the gap sign, the key from published surfaces, and the fibre sign with the joined rule. Others found the faults on the outer skin and in the third sign, and moved the trace.

Upstream: scans, published surfaces and predictions by the Vesuvius Challenge and its partners (scans CC BY-NC 4.0 [11]). The surface network is by the first-place team of the organisers' contest; we treat its output as CC BY-NC 4.0. ATLAS-30K is by Qualzz20 (MIT).

## Data and code availability

**Public code, models, and datasets:**
- Geometry-only flattened papyrus surface atlas across 23 specimens: [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) (**CC BY-NC 4.0**).
- Portable CT geometry and field operators: [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (MIT).
- Review protocol and orientation/mesh QA helpers: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Public CT scans, surface predictions, and [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K) (**CC BY-NC 4.0** / MIT).

**Limitations on redistributed artifacts:** Internal working logs and the full 6,915-piece position table (which includes reserved evaluation scroll identifiers) are retained offline rather than redistributed here. Tables derived from the scans remain under **CC BY-NC 4.0**.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. E. G. Turner (1978). The terms 'recto' and 'verso'. The anatomy of the papyrus roll. Papyrologica Bruxellensia 16, Brussels. https://zenon.dainst.org/Record/000289999
2. David M. Schaps (2010). Papyrology. In: Handbook for Classical Research, Routledge, ch. 29. https://doi.org/10.4324/9780203844373-29
3. I. Bukreeva, A. Mittone, A. Bravin, G. Festa, M. Alessandrelli, P. Coan et al. (2016). Virtual unrolling and deciphering of Herculaneum papyri by X-ray phase-contrast tomography. Scientific Reports 6, 27227 (corrigendum 2016). https://doi.org/10.1038/srep27227
4. Inna Bukreeva, Michele Alessandrelli, Vincenzo Formoso, Graziano Ranocchia, Alessia Cedola (2017). Investigating Herculaneum papyri: An innovative 3D approach for the virtual unfolding of the rolls. arXiv:1706.09883. https://arxiv.org/abs/1706.09883
5. Sara Stabile, Francesca Palermo, Inna Bukreeva, Daniela Mele, Vincenzo Formoso, Roberto Bartolino, Alessia Cedola (2021). A computational platform for the virtual unfolding of Herculaneum Papyri. Scientific Reports 11, 1695. https://doi.org/10.1038/s41598-020-80458-z
6. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. (2026). Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2, 23 November 2026). https://arxiv.org/abs/2606.29085
7. Vesuvius Challenge (2025). Vesuvius Challenge - Surface Detection. Kaggle competition, started 13 November 2025. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection
8. Adam Betka (2026). HerculeX. Software, GitHub (MIT). https://github.com/adambetka2/HerculeX
9. krn17 (2026). rectosnap: Air-Gap-Barrier DP Recto Label Snapper. Software, GitHub, created 23 December 2026, self-reported. https://github.com/krn17/rectosnap
10. DomRusso2 (Domenico Russo) (2026). sheetcheck. Software, GitHub, created 26 July 2026, self-reported. https://github.com/DomRusso2/sheetcheck
11. Vesuvius Challenge (2026). Vesuvius Challenge - CT Scans of Herculaneum Papyri. Data, Registry of Open Data on AWS, CC BY-NC 4.0. https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
12. Qualzz20 (2026). ATLAS-30K. Data, Hugging Face (MIT). https://huggingface.co/datasets/Qualzz20/ATLAS-30K
13. M. Krause, J. M. Hausherr, B. Burgeth et al. (2010). Determination of the fibre orientation in composites using the structure tensor and local X-ray transform. Journal of Materials Science 45, 888-896. https://doi.org/10.1007/s10853-009-4016-4
14. A. Tournié, K. Fleischer, I. Bukreeva, F. Palermo, M. Perino, A. Cedola et al. (2019). Ancient Greek text concealed on the back of unrolled papyrus revealed through shortwave-infrared hyperspectral imaging. Science Advances 5(10), eaav8936. https://doi.org/10.1126/sciadv.aav8936
15. RDS777 (2026). reader-v5-layer-order: a layer-order check from the shape of the sheet that needs no model. Software, Hugging Face, no date shown, self-reported. https://huggingface.co/RDS777/reader-v5-layer-order
16. Dreamskid (2026). HercuLabels. Data, Hugging Face, version 2026.12.27.1, CC BY-NC 4.0. https://huggingface.co/datasets/Dreamskid/herculabels
17. Ammar-S-Malik (2026). QuietInk: Does training an ink model on the blank backs of papyrus make it mark less false ink? Software, GitHub, created 25 December 2026, self-reported. https://github.com/Ammar-S-Malik/QuietInk
