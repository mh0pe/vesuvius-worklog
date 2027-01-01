# Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/04-simulated-stroke-and-photo-supervision-transfer.tex) · [PDF](pdf/04-simulated-stroke-and-photo-supervision-transfer.pdf)*

## Abstract

Simulated ink could reduce the need for photograph-derived labels in X-ray computed tomography of carbonized papyrus. We tested whether detectors that locate planted strokes also find ink identified by infrared photography on three opened Herculaneum papyri. The main detector recovered 386 of 584 faint simulated strokes. On unmodified CT, 643 of its 3,230 points lay on photographed ink (19.9%), close to the ink share of the area searched (20.0%). Two photograph-supervised models scored 37.2% and 36.0% in a retrospective comparison at matched sampling and window size. We then crossed two network architectures with both training regimes, using the same starting weights within each pair and holding out one papyrus at a time. Across two seeds and 646 mixed windows, photograph supervision increased the fraction of points on real ink by 1.78 percentage points for a U-Net (95% spatial block interval −0.21 to 3.81) and 1.49 points for a plane-group ResNet (−0.49 to 3.37). In a separate test, we replaced voxel columns inside measured stroke outlines. A reader trained on these transplants placed 76.75% of its points inside outlines filled with donor ink and 77.15% inside the same outlines filled with apparently bare tissue (difference −0.40 points, −1.49 to 0.66). On unmodified CT, it placed 16.95% of its points on photographed ink. Thus a transfer procedure can supply a strong localisation cue even without annotated donor ink.

**Keywords** · ink detection, domain adaptation, synthetic strokes, computed tomography, manuscript imaging

## 1. Introduction

Parker and colleagues demonstrated detection of carbon ink in X-ray computed tomography (CT) of papyrus [1]. The public training data consist of opened fragments with infrared photographs registered to their CT volumes. The published evaluation divides each fragment into halves, allowing the same fragment to contribute to both training and testing [2].

Published results differ on transfer to new manuscripts. The 2023 prize page says that models taught on fragments did not seem to work on a rolled scroll until they were adapted to it [3]. A later paper reports ink traces on two unseen rolls from a detector taught on photographed fragments [4]. A contest participant left whole rolls out and gained .06 to .17 in F1 over marking everything [5]. With optical height maps, leaving one papyrus out brought the median Dice from .89 to .475 [6].

Simulated ink would remove the shortage of labels. Teaching on simulation alone can work if it is varied enough [7], and it matched real data in one X-ray study [8]. In brain imaging one network kept 84% of its real-data score and another collapsed [9]. For papyrus, a participant's survey found no model taught on synthetic ink that was tested on human labels of another roll, and warns that its search was incomplete [10]. The nearest test runs the other way, with planted brightness shown to a reader taught on real ink [11].

We tested whether a detector trained on simulated strokes localises ink identified independently by infrared photography. We planted strokes in the evaluation fragments to test the effect of the CT background and compared supervision sources at matched sampling to determine whether the scan retained a localisable ink signal.

## 2. Data

**CT for simulation.** We used published surface volumes obtained by resampling CT along a traced papyrus sheet. The detector learned on PHerc. 139 and 814, scanned at 59 and 78 keV and averaged over 32 by 32 pixels to about 75 µm per sample. Fresh tests put new strokes in 265 pieces of CT from PHerc. 9B, 139, 343P, 500P2, 814 and 841; 73 of them are those of the first test.

**Photographed ink.** Six opened fragments with infrared ink masks: PHerc. Paris. 1 fr. 34 and 39, PHerc. Paris. 2 fr. 47 and 143, PHerc. 51 cr. 4 fr. 8 and PHerc. 1667 cr. 1 fr. 3. Fragments of one papyrus count as one. All were scanned at 3.24 µm. Recorded energies are 54 keV (Paris. 1 fr. 34, Paris. 2 fr. 47), 53 (PHerc. 51) and 70 (PHerc. 1667). The prepared public release specifies 9 µm sampling in each dimension and 16 depth planes. Five of the six fragments had already been resampled to 7.91 µm. PHerc. 1667 was kept for information, never for teaching or choosing.

The project had previously used the fragments and initial stroke panel. We therefore report development performance throughout, including comparisons that excluded the evaluated papyrus from a particular training run.

## 3. Methods

**Simulated strokes.** A stroke is a smooth straight or curved ridge, added to or multiplied into the CT, brighter or darker than the papyrus. Training strokes were 1.4 to 4.1 samples wide (up to 5.1 when blurred) with peaks of 14 to 85 grey levels. The first test has 73 backgrounds with eight strokes each (584 cases), at a peak of 24 (faint) or 72 (strong). In a second form of the test the strokes slope through the planes and their contrast follows the local brightness. A stroke counts as found if the first of five returned points within two samples of its centre has the right direction (15 degrees), depth (one plane) and sign.

**Detectors taught on strokes.** The main one is a U-Net with 18.8 million parameters that reads 13 planes of 33 by 33 samples. A second has 9.1 million. A third continues the second with 60% of its strokes drawn like measured writing: 2 to 9.5 samples wide with a flat top, 12 to 40 long, peaks 4 to 40, patchy, in a thin layer on one face of the sheet. None used pretrained weights, and each was trained once.

**Test on photographed ink.** The fragments were averaged to 72 µm and cut into windows of 33 by 33 samples (2.4 mm). Each detector returned five points in the inner 1.7 mm. In windows that hold both ink and bare papyrus we count points on ink and subtract the ink share of the area searched. We repeated this at 144 µm, where real strokes are about as wide in samples as the first simulated ones.

**Networks supervised by photographs.** ConvNeXt-Tiny, EfficientNetV2-S and a ResNet-34 that reads the planes in groups started from ImageNet weights. Each network took CT as input and used the registered photograph-derived ink mask as its training target. They learned from 2.3 mm crops for a fixed 3,000 steps. The tested papyrus was left out whole, so for each of the three main papyri the teaching came from the two others. No test score was read during training. Two older small networks, taught the same way from random weights on crops of 0.3 and 1.2 mm, are shown too. The wider is our best earlier method.

**Native-resolution evaluation.** Each 0.30 mm field contributed five spatially separated points from its inner 0.21 mm. We retained 1,385 fields containing both ink and bare papyrus. This selects stroke edges, where ink occupied 46% of the evaluated area.

**Matched evaluation.** The native-resolution and simulated-stroke evaluations differed in field size and ink prevalence. We therefore scored the stored predictions of two photograph-supervised networks in the stroke-test windows. We averaged probabilities to 72 µm sampling and selected the five points, spaced more than four samples apart, with the highest summed score. All detectors used the same ink rule and interval calculation for this comparison.

**Crossed training.** We compared the stroke U-Net and the plane-group ResNet-34 with a common binary location task. Each read 13 CT planes of 33 × 33 samples at 72 µm. We replaced the U-Net’s joint angle, depth and sign output with a binary head and repeated edge planes at the input of the 16-channel ResNet. We held out each papyrus in turn. Within each architecture, fold and seed, the two fits used identical random initial weights, crops and spatial transformations. Each fit used 384 AdamW updates with 16 fields per update, eight from each training papyrus, and the same smoothed binary cross-entropy and Dice loss. Two seeds gave 24 fits.

For photograph supervision, the target was the infrared mask. For simulated supervision, we added four bright or dark strokes to each CT field and used the union of their projected half-maximum contours as the target. Ink already in the CT was unlabelled in this arm. We drew from four simulated variants during training and reserved a fifth for testing. Of 780 fields with sufficient support, the 646 mixed fields in Table 2 defined the common evaluation set. We repeatedly selected the highest remaining logit in the inner 23 × 23 area, excluding sites within four samples of any earlier choice, until we had five points. We evaluated the trained models both on untouched CT and on new injections into those fields.

**Uncertainty.** We obtained 95% intervals from 4,000 bootstrap samples of 4.6 mm blocks to retain dependence among neighbouring fields. The three primary papyri are independent manuscripts. Block resampling measures within-sample uncertainty and provides limited information about between-manuscript variation.

For the new fits we first averaged the two seed-specific hit fractions. We resampled blocks within each papyrus, keeping the same blocks for all paired comparisons. The interaction is the photograph-minus-simulation difference for the plane-group network minus the corresponding difference for the U-Net. These exploratory intervals condition on the fitted networks and the chosen papyri.

**Raw-volume pilot.** A later experiment used a small three-scale 3D U-Net and a separate simulator. Four native CT fields of one PHerc. 139 acquisition had explicit marks for ink and for negatives. Two fields supplied training data. Within each run we calibrated each model on the third field at the same two false-positive budgets, 1% and 5% of labelled negatives. We applied the resulting model-specific cutoffs unchanged to the fourth field. The pilot compared a frozen synthetic model, training on real data alone, fine-tuning on real data after synthetic training, and mixed training. Intensity alone supplied a reference. All arms used the same specimens and evaluation points in a repeat in a second computing environment. Average precision ranks only the judged points.

**Timing of decision rules.** Times below use Coordinated Universal Time on 21 and 22 December 2026.
- *Fresh stroke tests:* eight rules frozen at 23:21, before any detector ran on them. The first set failed one (22 of 24,017 volumes got four points instead of five). After a repair of the selection step a second set with a new seed passed.
- *Stroke detectors on photographs:* program frozen, no numeric mark recorded.
- *Photographs, first round:* no mark; the best network was named after its scores were seen.
- *Photographs, second round, new seeds:* rule written at 00:35, before the first new network was finished (01:06).
- *Photographs at 72 µm:* rule written at 01:54, before training.
- *Controls with planted strokes and displaced labels.* Both were exploratory. We subsequently applied the frozen detector trained with measured profiles to the same planted strokes. No threshold for a difference between networks was set.
- *One yardstick:* made on 28 December, after all results, no mark.
- *Crossed training and PHerc. 500P2 transfer.* We designed these exploratory analyses after reviewing the earlier comparisons. We used the final model from each fit without selection by its test score.

## 4. Results

### 4.1 The detector learns simulated strokes

| Faint strokes found by | First test, of 584 | Its second form, of 584 | Fresh set 1, of 9,756 | Fresh set 2, of 7,420 |
|---|---|---|---|---|
| First hand-built filters | 65 (11%) | 29 (5%) | 922 (9%) | 694 (9%) |
| Broader filters | 139 (24%) | 42 (7%) | 1,390 (14%) | 1,039 (14%) |
| Small network taught on strokes | 89† (15%) | not checked | not run | not run |
| **Main network taught on strokes** | **386 (66%)** | **284 (49%)** | **5,726 (59%)** | **4,337 (58%)** |

**Table 1.** Unit: one simulated stroke. Of 584 strong strokes the main network finds 534, in the second form 547. † Rests on a stored report; we did not find its raw table.

The first test had been seen before the detector was frozen, one training choice (two thirds of the CT from 59 keV scans) was made after looking at it, and 72 of its 73 backgrounds are PHerc. 139, so the fresh sets are cleaner. On the four scrolls that gave no training CT the network finds 34 to 76% of the faint strokes of standard shape. So simulated strokes are found on new scrolls.

### 4.2 Localisation against infrared ink masks

| Points of | PHerc. 51 (445) | Paris. 1 (835) | Paris. 2 (1,950) | Three papyri (3,230) | Minus area share (95% range) |
|---|---|---|---|---|---|
| Ink share of the area | 18.2% | 17.7% | 21.4% | 20.0% | |
| **Main network** | 74 | 144 | 425 | **643 (19.9%)** | **-0.1 (-1.4 to 1.4)** |
| Second network | 71 | 138 | 431 | 640 (19.8%) | -0.2 (-1.5 to 1.2) |
| Network with realistic strokes | 73 | 137 | 452 | 662 (20.5%) | +0.5 (-1.0 to 2.0) |
| Fixed grid of five points | 80 of 444 | 141 of 821 | 414 of 1,931 | 635 of 3,196 (19.9%) | -0.1 (-1.3 to 1.1) |

**Table 2.** Points on photographed ink at 72 µm. Unit: one point; 646 windows in 131 blocks.

No network shows a gain on any of the three papyri. The two hand-built filters put 643 and 673 points on ink. A pooled gain above 1.4 points (main) or 2.0 (realistic strokes) lies outside the 95% range. At 144 µm the three gain +1.4 (-1.1 to 4.0), +1.9 (-0.4 to 4.3) and +0.8 (-1.8 to 3.7), the grid +1.6.

### 4.3 Effect of matching simulated stroke properties to real ink

Photographed strokes have median widths of 4.8 to 6.6 samples on the three papyri, the test strokes 2.5 to 3.3. The brightness change that can be put down to ink is 1.4 grey levels (0 to 2.2), like a simulated stroke with a peak of 5 to 6. On PHerc. 51 it is 2.8 (0.7 to 4.6), like a peak of about 11; on PHerc. Paris. 1 none can be measured (0.0, 0 to 2.0). The third network learned strokes of this kind well:

| Peak, grey levels | 0 | 4 | 6 | 12 | 24 |
|---|---|---|---|---|---|
| Main network, found % | 3.5 | 13.6 | 20.8 | 37.1 | 52.6 |
| Network with realistic strokes, found % | 4.8 | 40.8 | 58.5 | 83.5 | 96.0 |

**Table 3.** Realistic simulated strokes in sheets of PHerc. 139 held out by name; about 14% of crops from these sheets touch CT seen in training. Unit: one stroke, 2,048 at each strength. Peak 0 shows coincidence.

It still stayed at chance on photographed ink (Table 2).

### 4.4 Recovery of simulated strokes in the evaluation fragments

| Detector and peak | PHerc. 51 | Paris. 1 | Paris. 2 | Three papyri (95% range) |
|---|---|---|---|---|
| Main, 12 | 27.2% | 36.1% | 12.5% | 25.3% (21.7 to 28.9) |
| Main, 24 | 70.0% | 70.5% | 50.0% | 63.5% (59.7 to 67.1) |
| Measured profiles, 12 | 14.2% | 14.5% | 7.5% | 12.1% (9.6 to 14.7) |
| Measured profiles, 24 | 63.8% | 45.3% | 45.0% | 51.4% (47.7 to 54.8) |

**Table 4.** Recovery of standard strokes planted in bare papyrus at 72 µm. Peaks are added grey levels. Each cell covers 640 strokes per papyrus at the stated peak. The intervals resample windows 4,000 times within the observed set of papyri.

The matched replay used 80 windows per papyrus. Each window contributed two shapes, two profiles and both signs of contrast. Of 1,920 strokes at each peak, the detector trained with measured profiles recovered 232 at peak 12 and 986 at peak 24. At peak 72, it recovered 1,821 (94.8%). Under multiplicative contrast it recovered 13.0%, 49.5% and 93.9%, respectively. Its advantage on the profile-matched simulations in Table 3 did not extend to the standard shapes in these fragment backgrounds. Both stroke shape and background changed between the two tests.

The main detector retained sensitivity to planted strokes in the fragment CT. On PHerc. 51 it recovered 27% of planted strokes with contrast comparable to local ink. For photographed ink its point-hit rate differed from area prevalence by -1.6 percentage points (95% interval -4.9 to 1.8). Contrast alone appears insufficient to explain performance on this papyrus.

### 4.5 Photograph-supervised detection at matched sampling

We retrained the plane-group network on photographs with the CT averaged to 72 µm. Two seeds put 56.8 and 56.2 of 100 points on ink against 46.1 for the grid: +10.7 (8.6 to 12.8) and +10.1 (8.2 to 12.1). Both beat the grid on all three papyri; the rule asked for two. Over whole fragments, average precision was 1.4 to 2.3 times the ink share.

Table 5 compares supervision sources in the same evaluation windows.

| Points of | PHerc. 51 (445) | Paris. 1 (830) | Paris. 2 (1,960) | Three papyri (3,235) | Minus area share (95% range) |
|---|---|---|---|---|---|
| Ink share of the area | 18.2% | 17.8% | 21.3% | 19.9% | |
| Main network, simulated strokes | 76 | 144 | 430 | 650 (20.1%) | +0.2 (-1.2 to 1.5) |
| Plane-group network, photographs, seed 1 | 170 | 266 | 769 | 1,205 (37.2%) | +17.3 (14.7 to 19.9) |
| Plane-group network, photographs, seed 2 | 171 | 257 | 738 | 1,166 (36.0%) | +16.1 (13.4 to 18.8) |

**Table 5.** Descriptive, made after all results. Windows, ink rule and ranges of Table 2; tested papyrus left out of the teaching. Unit: one point; 647 windows in 131 blocks. The ink masks come from another public set on a 9.36 µm grid and were rescaled, so the main network has 650 points here and 643 in Table 2.

Both photograph-supervised runs exceeded area prevalence by 13 to 20 percentage points on each papyrus, with all intervals above zero. Their overall gains over the main stroke detector were 17.2 (14.3 to 20.2) and 16.0 (12.9 to 19.0) percentage points.

The retrospective comparison in Table 5 confounds supervision source with architecture, initial weights, number of planes (16 versus 13) and surrounding CT context. At 9 µm, two smaller networks both used random initialisation and 0.3 mm fields of 13 planes (Table 6). Photograph supervision was associated with a 4.6-point advantage (2.5 to 6.8). Simulated strokes for the other network were drawn at approximately 75 µm per sample, eight times coarser than the test.

### 4.6 Transfer of photograph supervision across held-out papyri

We reconstructed all 9,732 field locations from the archived index and the six exposed CT mosaics. For each location we checked the tissue area, the number of eligible centres and the number of those centres on the infrared ink mask. All three counts agreed with the original record at every location. The 1,385 mixed fields on the three evaluation papyri covered 136 spatial blocks. Of 732,665 eligible centres, 337,123 (46.01%) lay on ink. We kept the 63 fields from PHerc. 1667 separate. This check verifies the denominator of Table 6. We used the same field coordinates for the subsequent comparison with public detectors.

| Points on ink, % | PHerc. 51 (145 fields) | Paris. 1 (374) | Paris. 2 (866) | Three papyri (1,385) | Minus grid (95% range) | PHerc. 1667 (63) |
|---|---|---|---|---|---|---|
| Ink share of the area | 47.8 | 47.5 | 45.1 | 46.0 | | 45.6 |
| Fixed grid | 48.1 | 47.5 | 45.1 | 46.1 | | 45.1 |
| Small network, simulated strokes | 47.0 | 45.3 | 45.1 | 45.4 | -0.7 (-2.4 to 0.9) | 43.5 |
| Small network, photographs | 55.9 | 49.4 | 49.3 | 50.0 | +3.9 (2.3 to 5.5) | 45.1 |
| Wider small network, photographs | 58.6 | 51.6 | 49.1 | 50.8 | +4.7 (2.8 to 6.6) | 49.5 |
| EfficientNetV2-S, two seeds | 63.2, 63.9 | 60.4, 61.7 | 54.9, 56.3 | 57.3, 58.5 | +11.2, +12.4 | 50.2, 46.3 |
| ConvNeXt-Tiny, two seeds | 71.2, 70.8 | 66.4, 66.1 | 59.8, 63.6 | 62.8, 65.0 | +16.7, +18.9 | 56.5, 52.1 |
| Plane-group ResNet-34, two seeds | 77.1, 75.4 | 66.8, 67.1 | 64.3, 62.3 | 66.3, 65.0 | +20.2, +18.9 | 55.2, 54.3 |

**Table 6.** Each papyrus held out in turn, 9 µm. Unit: one point, five per field (6,925 on the three papyri, 136 blocks). The lowest lower limit in the last three rows is +8.9.

All six trainings beat the grid on each papyrus with the whole range above zero. In 16 of these 18 cases they also beat the best earlier method (not EfficientNetV2-S on PHerc. 51). The written rule asked the plane-group network to do so again on each papyrus. It did: +16.8 (10.8 to 24.0), +15.5 (11.0 to 20.2) and +13.2 (10.7 to 15.9). A second rule, that it would again be the best of the three, failed: 4,499 points against 4,502.

On PHerc. 1667 such a gain is not shown: +5.7 (-9.1 to 18.0) and +4.8 (-9.3 to 15.1), on 63 fields in 11 blocks. Against the fixed grid the network does gain there: +10.2 (3.7 to 18.0) and +9.2 (2.9 to 14.9).

The signal is tied to the place of the ink. With labels moved by 0.14 mm about half of the plane-group network's gain over the area share is left, at 0.43 mm nothing (-0.8 to +0.6 points). None of 16 simple CT cues exceeds 48.8% on the three papyri together (55.7% on PHerc. 51).

**Frozen public detectors.** We ran Reader V3 and V5 [14,15], Argus V3 [16] and three public hybrid network checkpoints [17] on the five prepared CT mosaics in their published forward orientation. We used one depth setting per reader. The V5 code centres the 16-plane stack and repeats outer planes to fill its 21-plane input. For the other models we repeated the last plane once to obtain 17 planes. We applied the same five-point search as in Table 6 to every prediction map.

| Reader | PHerc. 51 (%) | Paris. 1 (%) | Paris. 2 (%) | Pooled hits (%) | Gain over grid (95% interval) |
|---|---|---|---|---|---|
| Reader V5 | 81.24 | 67.86 | 67.85 | 4,796 (69.26%) | +23.18 (20.66 to 25.70) |
| Reader V3 | 72.14 | 59.25 | 60.28 | 4,241 (61.24%) | +15.16 (12.81 to 17.48) |
| Argus V3 | 74.48 | 60.32 | 61.43 | 4,328 (62.50%) | +16.42 (14.18 to 18.68) |
| Hybrid 43, 60k | 69.10 | 54.60 | 53.53 | 3,840 (55.45%) | +9.37 (7.24 to 11.51) |
| Hybrid 42, 20k | 71.59 | 53.64 | 55.22 | 3,913 (56.51%) | +10.43 (8.17 to 12.67) |
| Hybrid 43, 20k | 72.69 | 51.71 | 55.33 | 3,890 (56.17%) | +10.09 (7.87 to 12.33) |

**Table 6a.** Public readers on the same 1,385 mixed fields at 9 µm. Each reader selected 6,925 points. The fixed grid placed 3,191 points on ink (46.08%). Gains are paired percentage-point differences with percentile intervals from 4,000 resamples of the 136 spatial blocks. Hybrid labels give the seed and number of training updates in thousands.

All six readers exceeded the grid on the pooled fields. Reader V5 had the highest observed hit fraction (69.26%). The three hybrid checkpoints share a model family and two share a training seed. Prior exposure to the evaluation fragments cannot be excluded for all readers, so these comparisons measure localisation on shared fields and cannot establish transfer to unseen manuscripts.

### 4.7 Ranking stability in a raw-volume development experiment

| Training or control | Average precision, first run | Repeat | Hits at 5% | False calls at 5% |
|---|---:|---:|---:|---:|
| Intensity alone | 0.5193 | 0.5193 | 5 | 2 |
| Real only | 0.0536 | 0.0721 | 0 | 0 |
| Synthetic, frozen | 0.5941 | 0.5928 | 4 | 0 |
| Synthetic, then fine-tuned on real | 0.1487 | 0.0861 | 0 | 0 |
| Synthetic and real mixed | 0.6390 | 0.3523 | 0 | 0 |

**Table 7.** One development field of PHerc. 139. Hits are out of 20 positive vertices and false calls out of 241 explicit negatives. Both runs gave the counts shown at the 5% calibration cutoff. The judged vertices lie on sparse annotation strokes. All other voxels were unjudged.

Mixed teaching ranked first on the initial run and fell below the intensity control on the repeat. At the stricter cutoff none of the four learned models found a marked positive on either run. Even at the looser cutoff the mixed model made no calls. Its change in average precision reflects the order it gave the judged points. The frozen model gave the more repeatable ranking, while intensity alone found one more positive at a cost of two false calls. Points along a stroke are correlated. The blank space between annotations supplies no estimate of false calls in the full volume.

### 4.8 Crossing architecture and training regime

| Network | Simulated targets | Photographic targets | Paired change, points (95% interval) |
|---|---|---|---|
| Stroke U-Net | 18.93% | 20.71% | +1.78 (−0.21 to 3.81) |
| Plane-group ResNet-34 | 19.89% | 21.38% | +1.49 (−0.49 to 3.37) |

**Table 8. Localisation on unmodified CT.** Each percentage averages two seeds, each contributing 3,230 points in 646 mixed fields across 131 blocks. The ink share of the eligible area was 19.97%.

Photograph supervision increased the pooled hit fraction for each seed in both architectures. For the U-Net the two differences were +2.48 and +1.08 points, and for the ResNet they were +1.86 and +1.11 points. The difference between architectures in this response was −0.29 points (95% interval −2.36 to 1.65). The direction varied across papyri. On PHerc. 51 the respective differences were −0.56 and −2.47 points, compared with +3.21 and +2.05 on Paris. 2.

The simulated targets occupied 14.98% of the area on the new injections. The simulation-trained U-Net placed 90.22% and 90.37% of its points on those targets, and the corresponding ResNet placed 83.37% and 83.90%. Both architectures therefore learned the synthetic task even though their hit fractions on photographed ink remained close to the ink share of the field.

### 4.9 Transfer of measured outlines and CT contrast

We examined whether the 72 µm simulation grid preserves the area of outlines copied from a photographed fragment. From the published PHerc. 500P2 ink and tissue masks on a 4.8 µm grid, we extracted 34 connected components with area at least 0.30 mm². A 72 µm cell was positive when at least 113 of its 225 fine samples contained ink. All 34 components retained positive cells. Their summed area changed from 79.192 to 79.072 mm², with a median absolute area change of 0.41% per component. This area check alone cannot establish preservation of narrow branches.

To carry measured CT variation with the outlines we reconstructed the nonlinear transformation between two public CT representations of PHerc. 500P2. The centres and areas of all 34 components agreed with the archived registration table to its stated precision. Two public ink maps agreed on the displacement of 23 components within 0.2 mm. We moved these components by the mean displacement and excluded potential evaluation sites within 1.6 mm of the remaining components. The registered CT had 13 depth bins at 8.86 µm spacing and 70.88 µm lateral sampling after averaging. Within the moved mask, we subtracted the local mean of nearby unmarked tissue in each plane, using Gaussian weights with a six-cell standard deviation. The residual includes tissue texture and alignment effects as well as any ink signal.

We added crops of this residual to independent fragment backgrounds. A four-layer convolutional reader with a binary head learned to locate the planted regions in two papyri and was tested on the third. Each fit used 512 updates with 24 windows per batch. Across three folds and two seeds, 94.40% of selected points lay on newly placed masks, which occupied 30.10% of the area. Donor material could recur across placements. On the corresponding 646 untouched fields the same models placed 20.37% of points on photographed ink, a gain of 0.41 points over area share (95% interval −1.07 to 1.85). The sharp boundary of the copied residual may supply a cue absent from natural ink.

**Matched control with an independent simulator.** We repeated the experiment with Kundu’s published transplantation function [11]. It replaces whole voxel columns inside a stroke outline after matching the donor’s mean and standard deviation to the target in each plane. We reserved one third of the donor blocks before sampling. Twenty-six PHerc. 500P2 fields supplied the training strokes. The test used 16 other stroke fields and 53 unmarked fields from the reserved blocks. For each target we scored three versions at identical locations, with the same reader and outline. The first received donor ink, the second received apparently bare donor tissue through that outline, and the third retained the original CT. We held out each target papyrus in turn and repeated the three fits with a second seed.

The outlines occupied 21.31% of eligible sites. The reader placed 76.75% of its points inside outlines filled with ink, 77.15% inside outlines filled with unmarked tissue and 21.64% inside the corresponding locations on untouched CT. The paired difference between ink and bare replacements was −0.40 points (95% interval −1.49 to 0.66). Bare replacement exceeded untouched CT by 55.51 points (53.38 to 57.56). Against actual photographed ink on the untouched fields the hit fraction was 16.95%, or 3.02 points below area prevalence (1.77 to 4.28 below). These intervals condition on the sampled donor tissue. They do not measure variation across new donors.

### 4.10 Evaluation on PHerc. 500P2

We reversed the transfer direction and trained the same four-layer reader on the three primary papyri. The two supervision regimes used matched starts and draws at each seed. We evaluated them on 67 PHerc. 500P2 fields in 27 blocks that contained both ink and bare papyrus under both placements. Each fit selected 335 points.

| Reference | Area on ink | Simulated targets | Photographic targets | Paired change, points (95% interval) |
|---|---|---|---|---|
| Published | 23.03% | 20.90% | 24.93% | +4.03 (0.15 to 8.42) |
| Moved | 23.99% | 20.75% | 26.72% | +5.97 (0.37 to 12.34) |

**Table 9. PHerc. 500P2 transfer.** Predictions were fixed before scoring against either reference. Fractions average the two seeds.

The photograph-trained reader outscored the simulation-trained reader under both placements. Its own gain over area share remained uncertain at +1.90 points (−1.89 to 5.93) and +2.73 (−1.87 to 7.36), respectively. The published and moved labels describe the same material. Agreement between the two comparisons supplies a sensitivity check on placement.

## 5. Negative results and sources of error

- **A corrected explanation.** We first wrote that real ink is far weaker than the simulated strokes, comparing a mean over depth with a peak. In one measure the difference under real ink, papyrus structure included, is about half that of a faint simulated stroke.
- **A repair without a network** failed two of eight rules on the second fresh set.
- **One papyrus as teacher.** The last layer of a public ink model, taught on the photograph of PHerc. 343P, did worse on PHerc. 500P2: average precision .582 to .557, false marks 407 to 1,872 of 47,223.
- **A later filter with the same pattern** doubled the finds of strokes planted in ink maps (6.9 to 13.9 of 100†) and moved known strokes on two scrolls by -0.1 and -0.9†.
- **A small 3D network** ranked ink against bare papyrus at .431 and .485 on two left-out scrolls (chance .5). Three other arms of the same run reached .54 to .66, so this speaks for that network only.

## 6. Limitations

1. **Scope of the matched fits.** Table 8 controls architecture, starting weights, image context and update count within each pair. Its binary task and short training schedule differ from the original experiments. Adding strokes changes both the inputs and the labels, so the comparison estimates the effect of a training regime.
2. **Evaluation fields and ink prevalence.** Table 2 uses 1.7 mm squares with 20% ink, Table 6 0.21 mm squares with 46%. Their shares must not be compared. Table 5 removes this difference only for one kind of photograph network at 72 µm, and it was made after all results.
3. **Scope of the simulators.** Both transplant experiments used one donor and displacements estimated from two ink models. Tissue outside the labelled regions can contain missed ink. The bare replacements therefore control for the shape of a transplant without ruling out every trace of ink.
4. **One fit per original stroke detector.** Some simulated training strokes lay partly in air. The matched fragment replay measures recovery for these particular fits. The intervals in Table 4 quantify variation among sampled windows. They omit uncertainty across training seeds and new papyri.
5. **Scans differ.** Training CT was scanned at 1.1 and 2.4 µm, the fragments at 3.24 µm, then resampled up to twice. The original simulation planes lie about 17 µm apart. The prepared fragments have 9 µm depth spacing.
6. **Contrary hints.** On PHerc. 1667 the main network lies above the area share (+4.3, 1.0 to 7.3; 13 blocks); the grid nearly does (+3.0, -0.4 to 5.8). Of 18 ranges for three filters, three lie above zero, all on PHerc. 51.
7. **Transfer.** Photograph teaching held on three papyri left out of training. On a fourth a gain over the older method remains uncertain. In the raw-volume pilot every real field came from one acquisition. Hardware and software changed together in the repeat, so the cause of the ranking change remains open. Neither a second specimen nor the crossed experiment on photographed fragments was tested by that repeat.
8. **Limits of the localisation outcome.** Average precision per fragment is .17 to .55 over the six trainings, at ink shares of .10 to .18. No letter was read. Thinning or thickening the labels by one pixel moves the scores by about five points.

## 7. Discussion

In Kundu’s injection test [11], a reader trained on real ink responded weakly to planted brightness changes but detected 72% of real ink transferred into another roll. Our experiment changes the direction of transfer. Sensitivity to planted brightness changes did not establish sensitivity to photographed ink on the three evaluation papyri. In our use of the same transplant function, the reader learned from replacements. It responded nearly equally to transplanted ink and bare tissue, so the replacement itself supplied a strong cue. The different training regime, donor and endpoint prevent a direct comparison with Kundu’s recovery rate.

Successful simulation in other settings [7, 8] may depend on the network [9]. In the crossed comparison the differences between training regimes were similar for both architectures. The intervals admit both negligible gains and gains of several percentage points. Pretraining, longer optimisation and the larger spatial context of the original photograph models remain plausible contributors to their stronger performance.

For photographs, our result agrees with reports that teaching on real ink carries over in part [4, 5] and unevenly between papyri [6]. Leaving the whole papyrus out is stricter than splitting fragments [2]. A transfer claim should state how the model was chosen [12], so we give all six trainings.

Photographs are not the only teacher. Public readers taught on machine labels of real ink, drawn from finer scans [13], find photographed ink too. By our own scoring one such reader [14], not taught on these fragments by our reading of its label list, separates ink from bare papyrus with an area under the curve of .72 to .83 on five of the six. With at most 1% false ink on blank papyrus and on the back of the sheet it finds 26.5% of the stroke length, the mean of five fragments (13 to 47%). So the contrast is between real and drawn ink.

## 8. Conclusions

A detector trained to recover simulated strokes retained that ability in CT from the evaluation fragments, but its five returned points fell on photographed ink about as often as expected from area prevalence. Photograph-supervised networks extracted a signal in the same windows at the same sampling. A matched experiment with both architectures yielded small and uncertain advantages for photograph supervision. Their size falls well short of the historical performance gap. Copying CT contrast from measured outlines left a large gap between recovery of planted material and localisation of natural ink. A matched bare-tissue replacement control is important when interpreting that recovery.

## 9. Contributions and acknowledgements

Artificial intelligence agents under the direction of the project lead did the work in December 2026: one group the first test, filters and small networks, a second the main detector and photograph networks, a third the realistic strokes. A separate reviewing agent rebuilt the fresh sets, reran the detector with identical output, recomputed the scores and added two controls. Another agent, who checked this draft, made Table 5. Neither is an outside review.

Fragment CT and photographs: Vesuvius Challenge and EduceLab [2], through a rescaled copy by J. Rudolph and a prepared release by paranke (CC BY-NC 4.0 on its card). Ink masks for Table 5: the Hugging Face set `vincentl065/herculaneum-ink-labels` (CC BY-NC 4.0). Scroll CT: Vesuvius Challenge open data (CC BY-NC 4.0). Code: PyTorch, timm and public ImageNet weights, whose licences our records don't state.

## Data and code availability

**Public code, models, and datasets:**
- Frozen 4-fold Greek letter classifier (`B2`): [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) (**CC BY-NC 4.0**).
- Paired and single-view damaged-crop research adapters: [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) (**CC BY-NC 4.0**).
- Review skill, adapter loader, and control scripts: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Public changelog and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).

**Limitations on redistributed artifacts:** Trained intermediate weights from the 24-fit transfer grid and point-by-point predictions are retained offline pending separate artifact review. Source opened-fragment CT and infrared photograph files are governed by their originating server terms and EduceLab-Scrolls (**CC BY-NC 4.0**, `arXiv:2304.02084`) and are not redistributed here.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. C. S. Parker, S. Parsons, J. Bandy, C. Chapman, F. Coppens, W. B. Seales (2019). From invisibility to readability: Recovering the ink of Herculaneum. PLOS ONE 14(5). https://doi.org/10.1371/journal.pone.0215775
2. S. Parsons, C. S. Parker, C. Chapman, M. Hayashida, W. B. Seales (2023). EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
3. Vesuvius Challenge (2024). Vesuvius Challenge 2023 Grand Prize awarded: we can read the first scroll! scrollprize.org, 5 February 2024. https://scrollprize.org/grandprize
4. G. Angelotti, S. Parsons, F. Nicolardi, Y. Nader, S. Johnson, D. Josey et al. (2026). Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085. https://arxiv.org/abs/2606.29085
5. khj1222 (Hyojun Kwon) (2026). vesuvius-challenge: ink detection working record. Software and notes, GitHub, self-reported. https://github.com/khj1222/vesuvius-challenge
6. G. Angelotti, F. Nicolardi, P. Henderson, W. B. Seales (2026). Ink detection from surface topography of the Herculaneum papyri. Scientific Reports 16, 27835. https://doi.org/10.1038/s41598-026-58467-1
7. J. Tobin, R. Fong, A. Ray, J. Schneider, W. Zaremba, P. Abbeel (2017). Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World. arXiv:1703.06907. https://arxiv.org/abs/1703.06907
8. C. Gao, B. D. Killeen, Y. Hu, R. B. Grupp, R. H. Taylor, M. Armand et al. (2023). Synthetic data accelerates the development of generalizable learning-based algorithms for X-ray image analysis. Nature Machine Intelligence. https://doi.org/10.1038/s42256-023-00629-1
9. T.-L. Hsu, T.-Y. Lai, C.-T. Lin, C.-H. Huang, W.-C. Wang (2026). Synthetic-to-Real Transfer in Cerebral Microbleed Generation and Segmentation. arXiv:2610.00743. https://arxiv.org/abs/2610.00743
10. Alex55288 (2026). inkbench: PRIOR_ART.md (Prior art: synthetic ink, augmentation, ensembling, and what failed). GitHub document, no date shown, self-reported. https://github.com/Alex55288/inkbench/blob/main/PRIOR_ART.md
11. Sankur Kundu (Shakhtar-Sankur, 2026). ink-sensitivity: Injection-recovery tests for Herculaneum ink detection. Software and notes, GitHub, self-reported. https://github.com/Shakhtar-Sankur/ink-sensitivity
12. I. Gulrajani, D. Lopez-Paz (2020). In Search of Lost Domain Generalization. arXiv:2007.01434 (ICLR 2021). https://arxiv.org/abs/2007.01434
13. D. Russo (2026). Reader v2: beats every public 9 um ink model on the 116 keV First Letters scan protocol. Software and model, GitHub and Hugging Face, self-reported. https://github.com/DomRusso2/reader-v2
14. D. Russo (2026). Reader V3: clearer letters on scrolls it has never seen. Software and model, GitHub, MIT. https://github.com/DomRusso2/reader-v3
15. D. Russo (2026). Reader V5. Software and model, weights under CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
16. ruiconte. Argus V3. Model weights, Hugging Face. https://huggingface.co/ruiconte/argus-v3
17. ScrollPrize. Hybrid 3D–2D ink detection at 9 µm. Model weights, Hugging Face. https://huggingface.co/scrollprize/ink_9um
