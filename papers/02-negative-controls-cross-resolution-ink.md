# Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/02-negative-controls-cross-resolution-ink.tex) · [PDF](pdf/02-negative-controls-cross-resolution-ink.pdf)*

## Abstract

When an ink model reproduces a candidate mark on a sharper scan of carbonized papyrus, how much evidence does that give for ink? We compared marks selected by two coarse readers with marks on presumed blank backs and randomly selected controls. On PHerc. 1203, the canonical sharp model accepted 78 of 111 candidate marks (70%, 95% interval 61–79%). On PHerc. 841 the same model accepted 33 of 51 marks on the back (65%, 48–80%), 4 of 60 random spots there and 149 of 158 marks on the written face. The back result triggered the prespecified withdrawal of the ink claim on PHerc. 1203. In a subsequent comparison on the same PHerc. 841 locations, Hecate accepted 15 of the 51 back marks (29%, 15–43%) and 1 of 60 random spots. The canonical model also accepted all 15. The backs lack photographic verification, and one surface contributed 13 of Hecate’s 15 accepted marks. On PHerc. 332, where a single scan was sampled at two resolutions, the models accepted 101 and 57 of 120 back marks, respectively. Sharp-scan agreement depends on the model and on how locations are selected. Random background spots alone can substantially understate acceptance among selected marks on the same surface.

**Keywords** · ink detection, X-ray tomography, negative controls, independent replication, papyrology

## 1. Introduction

Carbon ink produces little contrast in X-ray computed tomography (CT) of the Herculaneum rolls. Trained networks can recover writing from these volumes [1, 2]. In one complete reading, the investigators compared scans at two resolutions by eye to assess whether the letterforms persisted [2].

For faint marks, an automated procedure can select candidates on a coarse scan and evaluate them with an ink model on a sharper scan. Its evidential value depends on how often the second model accepts marks produced on unwritten papyrus. A negative control must therefore reproduce the first model’s selection step [3].

Networks of different design share mistakes far more often than chance [4]. Places picked and confirmed by related analyses can look real when they are not [5], and pure noise returns the template used to search it [6]. In image registration a deliberately wrong alignment reached a correlation of .99 [7].

One contest participant carried marks shared by two readers from a 9.4 µm to a 2.4 µm scan. On three of four patches they were found 1.7 to 2.5 times as often on air gaps as elsewhere; the author notes that a control on known text is missing [8]. Another tool tests agreement across resolutions against shifted copies [9]. Rates of false ink on blank papyrus are public for single readers [10, 11]. We found no published count of how often the confirmation step itself accepts marks where no writing is known.

We test the confirmation step with ink models, examine what their maker says about the teaching maps, and measure agreement between scans without any ink model. A later PHerc. 172 experiment shows what is shared when a second look comes from another depth or another tracing of one scan.

## 2. Data

A *reader* is a network that turns CT into a map of ink scores from 0 to 1. A sheet has a *written side* and a *back*. A traced sheet is stored as CT resampled in layers parallel to the papyrus. Reading the layers in reverse order reads the back.

**Table 1. Scan pairs and controls by specimen.**

| Scroll | Coarse input | Sharp input | Role |
|---|---|---|---|
| PHerc. 1203 | 9.362 µm, 113 keV | 2.403 µm, 77 keV, separate scan of a fifth of the height | under study, no known writing; sheets traced by program |
| PHerc. 841 | 9.366 µm, 113 keV | 2.403 µm, 77 keV, separate scan | three published surfaces, 37.4 cm²; the back is the control |
| PHerc. 332 | 9.6 µm, the same scan at a quarter of the sampling | 2.399 µm, 78 keV | five sheets traced by program; the back is the control |
| PHerc. 139 | 9.362 µm, 113 keV | 2.399 µm, 78 keV; 2.403 µm, 77 keV; separate scans | test without ink models |

PHerc. 332 therefore tests changes in spatial sampling within a single acquisition.

**Coarse readers.** Reader V3 and Reader V5, public models by one author [12, 13]. By the maker's pages PHerc. 841 taught neither, and PHerc. 332 did not teach Reader V5. Neither PHerc. 332 nor PHerc. 1203 is among the six papyri behind Reader V3's labels [14]. The page of Reader V5 doesn't mention PHerc. 1203. Our own check on PHerc. 841 failed its validity test (61.5 of 100 pairs in the right order, 65 asked).

**Sharp models.** Two public models of the Vesuvius Challenge for 2.4 µm scans: `ink_canonical_2um` (the *first model*) and Hecate (the *second model*). The second was built from the first: "We started from the canonical 2 µm ink detector" [15]. Neither page says whether PHerc. 332 or 841 taught it. The ink dataset named on the second model's page held a folder for PHerc. 841 on 1 November 2026, and none for PHerc. 332 or 1203†. Yet the maker of Reader V3 writes of PHerc. 841 that "the team keeps the whole scroll for validation" [12].

"Known writing" on PHerc. 841 means the Challenge's published ink map of the sharp scan. It is a model's output, not a photograph. Nothing was trained or tuned here.

## 3. Methods

**Marks.** A *mark* is a connected spot of at least .12 mm² where both coarse readers score .6 or more within .3 mm of each other on the same side. It is the unit of analysis with ink models. *Random spots* are discs of 1 mm on bare papyrus, 2 mm or more from any mark.

**Acceptance criterion.** The sharp model accepts a mark when at least 30% of its area scores 0.5 or higher on the sharp map of the same face. We defined the criterion on PHerc. 1203 and applied it unchanged to the other scrolls. In the tables, “yes” denotes acceptance.

**Second sharp model on PHerc. 841.** For a post hoc comparison we regenerated the original selection from archived V3 and V5 maps. All 108 mark records matched the historical selection group, surface, two coordinates, area, length and clearance flag. These records comprise 51 marks selected by both readers and a separate selection of 57 using V5 alone. Hecate [15] scored all 6,322 prescribed tiles at the same locations, using its 64 central CT layers per orientation and a 256 × 256 pixel window. We combined overlapping predictions by Hann weighting. We retained a coarse pixel if more than 80% of its sharp samples were supported and a mark if more than half of its coarse pixels were retained. Every mark and control met the coverage requirement.

**Checks.** For PHerc. 1203 a straight-line map between the scans was fitted to 60 blocks of papyrus and checked on 30 others: median error 7.6 µm, nine in ten within 11.5 µm. Our copy of the first model repeats the published sharp map of PHerc. 841 (median difference .002 over 1,681 tiles in the control run).

**Uncertainty.** To account for spatial dependence, we resampled the 40 locations on PHerc. 1203 and 5 mm squares for the back controls and PHerc. 332. For Hecate on PHerc. 841 we report the outer limits of the Wilson interval and the percentile interval from 20,000 block resamples. The original canonical-model analysis used 10,000 block resamples for the selected back marks. The canonical-model rates for 158 written-face marks and 60 random back spots have Wilson intervals alone, which ignore spatial dependence.

**Test without ink models.** Five places on PHerc. 139 had been proposed as marks because two scans showed the same detail. We registered the scans on the papyrus around each place. We then correlated the brightness of the middle layers in a .69 mm window, at the place and at up to 1,736 nearby positions that don't overlap it. Both scans moved together, without the wrap-around at the edges that makes such tests reject too often [16]. The positions overlap each other; about 35 windows fit side by side. To measure power, strokes of .25 by .9 mm were planted in both scans at 40 unrelated places (26 for 78 and 77 keV).

**Decision rules and timing.**

**Table 2. Timing and decision criteria for the registered comparisons.**

| Test | Mark | Committed (UTC) |
|---|---|---|
| PHerc. 1203 | ink if the share of yes is at least half the rate on known writing, scores beat random spots at 1 in 100, and the right side beats the other | 24 Dec 2026, 01:37. Changed 02:40 to read only marks and 200 random spots; that change and the result were committed together, 03:23 |
| PHerc. 841 back | the first result holds if the range ends at .46 or less and falls if it starts above .46 | 24 Dec, 03:42; run 03:55 to 04:00; result 04:12 |
| PHerc. 332 | see 4.3 | 25 Dec, 00:21; places drawn by lot and fixed by checksum 00:36; result 01:57 |
| PHerc. 139 | 80% of planted strokes of 32 grey levels found, or "not answerable" | 22 Dec, 01:33; instrument corrected 03:43, before any outcome was opened; planted strokes 04:07; the places 05:53 |

At .46 on blank papyrus, half of the marks on PHerc. 1203 would be ink. The first rule named one surface of PHerc. 841 for the rate on known writing (48 of 52); all three were used (149 of 158), with the same outcome. The breakdowns by size, surface and cutoff and the ratios in 4.4 were made afterwards, for this paper.

For a post hoc paired analysis of PHerc. 841, we compared acceptance at each of the 51 selected locations when read from the back and from the opposite face. We resampled the 37 occupied 5 mm square blocks with replacement 20,000 times, keeping each pair together. We calculated a percentile interval for the difference in proportions accepted and repeated the comparison after omitting each surface in turn. We used the same paired block procedure to compare the two models on these 51 back marks. These intervals describe variation among blocks on the three observed surfaces.

## 4. Results

### 4.1 Acceptance of candidates on the target scroll and control backs

**Table 3. Acceptance by the first reader, by mark category.**

| Read by the first model | n | Yes | Share (95% range) |
|---|---|---|---|
| PHerc. 1203, marks | 111 | 78 | .70 (.61 to .79) |
| the same marks, other side | 111 | 23 | .21 (.14 to .29) |
| PHerc. 841 written side, marks | 158 | 149 | .94 (.90 to .97) |
| PHerc. 841 written side, surest spots of Reader V5 | 30 | 28 | .93 (.79 to 1.00) |
| **PHerc. 841 back, marks** | 51 | 33 | **.65 (.48 to .80)** |
| those .5 mm or more from ink on the written side | 23 | 12 | .52 (.27 to .76) |
| the 51 marks, other side | 51 | 12 | .24 (.11 to .38) |
| PHerc. 841 back, random spots | 60 | 4 | .07 (.03 to .16) |

Figures marked † in this paper rest on a written report; the raw table was not found or not opened.

On PHerc. 1203 the mean score was 0.547 for the selected marks and 0.201 for random spots. None of 1,000 random draws approached the observed difference. The team recorded an ink interpretation at 03:23. The back of PHerc. 841 then behaved the same way: the two shares differ by 6 points (-12 to 25). The lower bound for back acceptance exceeded the prespecified 0.46 threshold, triggering withdrawal of the claim 38 minutes later. If the rate on this back held for PHerc. 1203, 19% of its marks would be ink, with a range from none to 48%.

On the same back of PHerc. 841, the sharp model accepted 4 of 60 random spots but 33 of 51 marks selected by the coarse readers. At the random-spot rate, about three of those 51 marks would be accepted. The selection procedure therefore changes the relevant comparison group even with the scan and papyrus face held fixed.

One surface, C, gives most of the back marks: 27 of 34 get a yes, against 3 of 10 on surface A and 3 of 7 on B. On the written sides the counts are 45 of 49, 48 of 52 and 56 of 57. A and B together give 6 of 17 (.35, .17 to .59), too few to decide. Read in full, the back of C had scores of .5 or more on 12.9% of its area† and the written side on 12.4%†. On the back they lay in scattered blocks, and an artificial intelligence (AI) reader identified no rows or letters.

The sharp model accepted 25 marks from the back alone, four from the opposite face alone and eight from both faces. It rejected 14 from both. The paired excess for the back was 41.2 percentage points (95% block interval 18.0 to 61.8). Omitting surface A, B or C gave differences of 56.1, 45.5 and −5.9 points, respectively. The interval describes variation among blocks on the observed surfaces. The change of sign on omitting C limits generalization even within this scroll.

**Table 3a. PHerc. 841 controls at the same 30% area criterion.** The intervals in the last column are 95% limits for Hecate.

| Selection | Canonical model | Hecate | Hecate acceptance |
|---|---|---|---|
| Back marks selected by both readers | 33/51 | 15/51 | 29.4% (15.2–43.0%) |
| Subset at least 0.5 mm from front ink | 12/23 | 4/23 | 17.4% (0–37.1%) |
| Opposite face at the 51 locations | 12/51 | 6/51 | 11.8% (3.8–23.4%) |
| Random back spots | 4/60 | 1/60 | 1.7% (0–8.9%) |
| Strong V5 spots on the written face | 28/30 | 27/30 | 90.0% (74.4–100%) |

The canonical model accepted all 15 marks accepted by Hecate and 18 additional marks. Both rejected the remaining 18. The canonical model’s acceptance rate exceeded Hecate’s by 35.3 percentage points (95% paired block interval 23.9 to 47.9). Hecate accepted 1 of 10, 1 of 7 and 13 of 34 marks on surfaces A, B and C. Omitting C reduced the difference between models to 23.5 points (6 of 17 versus 2 of 17). In the separate selection based on V5 alone, Hecate accepted 16 of 57 marks (28.1%, 16.9–40.8%). The two selections can overlap.

### 4.2 Effect of mark size and acceptance threshold

**Table 4. Sensitivity of acceptance to size and decision threshold.**

| Yes | PHerc. 1203 | PHerc. 841 back | PHerc. 841 written side |
|---|---|---|---|
| marks under 1 mm² | 63 of 92 | 22 of 39 | 63 of 72 |
| marks of 1 mm² or more | 15 of 19 | 11 of 12 | 86 of 86 |
| 50% of the area asked, not 30% | 56 of 111 | 22 of 51 | 137 of 158 |
| 70% asked | 42 of 111 | 14 of 51 | 115 of 158 |

On the 51 PHerc. 841 back marks, Hecate accepted 21 at a 20% area threshold, 15 at 30%, seven at 50% and one at 70%. For the canonical model, asking 70% makes a yes 2.7 times as likely on the written side as on the back, instead of 1.5, and drops 34 more known marks. By share of area above .5, a mark from PHerc. 1203 outranks a back mark in 57 of 100 pairs (50 is chance), a written-side mark in 76.

### 4.3 A second scroll: one scan read coarse and sharp, two related models

**Table 5. Acceptance by related readers on PHerc. 332.**

| PHerc. 332, 120 places each | First model, yes | Second model, yes | Asked beforehand |
|---|---|---|---|
| Marks on the back, clear of ink on the written side | 101 = .84 (.75 to .92) | 57 = .48 (.37 to .58) | upper end .40 or less |
| Marks on the written side | 106 = .88 (.80 to .95) | 83 = .69 (.59 to .79) | none |
| Written side minus back, points | 4 (-6 to 15) | 22 (7 to 36) | 30 or more, lower end 15 or more |
| Random spots on the back | 67 = .56 (.46 to .66) | 8 = .07 (.02 to .14) | .05 or less |

Ranges are 97.5%, for two tries. The tries aren't independent, since the second model was built from the first. Neither meets any of the pass marks. The first finds ink on more than half of the random spots, so it is of no use on these sheets. As on PHerc. 841, Hecate accepted a larger fraction of selected back marks than of random spots. By sheet, the first model accepts 33 of 36, 31 of 34, 22 of 29, 11 of 17 and 4 of 4 back marks; the second 19, 23, 11, 1 and 3.

### 4.4 Relative evidence from acceptance and rejection

For the canonical model on PHerc. 841, a yes is 1.46 times as likely for a written-side mark as for a back mark (1.17 to 1.97). It would move even odds to about 59%. A no is .16 times as likely (.06 to .35) and would move even odds to about 14%. On PHerc. 332 the ratios for a yes are 1.05 (.95 to 1.16) and 1.46 (1.17 to 1.82), and for a no .74 (.39 to 1.40) and .59 (.43 to .81). There the written-side marks are not known to be ink, and these ranges treat marks as independent.

### 4.5 Potential dependence through model training

The following account of training lineage comes from the model developer’s documentation accessed on 27 and 28 December 2026.

- Reader V2 learned from "the team's ink map of each segment (from its finer scan)", cut at a threshold. For five of its six papyri these maps came from scans of 2.2 to 2.4 µm. For PHerc. 172 (4 of 70 segments) they came from the same scan as the input. The page of the labels says that "the teacher maps are model outputs, not human annotations" and that "they carry the teacher's errors" [14].
- Reader V3 is Reader V2 trained further: "the training data and the labels stayed the same" [12].
- Reader V5 adds hand labels and other sets to "the Reader V3 corpus" [13].

So a 9 µm reader that agrees with a 2.4 µm model may repeat what such a model taught it. The first model redraws the published sharp map of PHerc. 841 (section 3). A subsequent audit linked all 70 label-manifest entries to named recipes. For 66 segments across five papyri, the teacher-map filename contains the recipe named on the canonical 2 µm ResNet-152 model card. The other four entries, all PHerc. 172, identify a TimeSformer recipe. The manifest supplies no individual weight digest.

We also examined the first 16 KiB of each of the 70 public TIFF files and the associated object metadata. In every first image directory, the only text fields described the array shape and named the software (`optimized_inference` and `tifffile.py`). None of the objects supplied custom metadata. These records identify no checkpoint. The recipe names support the possibility of training dependence, but its contribution to the 65% acceptance rate remains unidentified. The same count could come from papyrus structure that looks like ink at both scales, from ink of the other side or a neighbouring sheet, or from real writing on the back.

The two coarse readers also share training material. Both drew the same 51 marks on the back of PHerc. 841. On known writing at least one of them finds .46 to .75 of the strokes, where independent failures would give .61 to .90†.

### 4.6 Without any ink model, scans agree almost everywhere

**Table 6. Agreement between scans of PHerc. 139 without ink predictions.**

| Place on PHerc. 139 | Scans, keV | Correlation | Nearby positions that reach it |
|---|---|---|---|
| 1 | 78, 113 | .989 | 981 of 1,736 (57%) |
| 2 | 78, 113 | .992 | 809 of 1,736 (47%) |
| 3 | 78, 77 | .960 | 386 of 1,736 (22%) |
| 3 | 78, 113 | .982 | 876 of 1,736 (50%) |
| 3 | 77, 113 | .939 | 458 of 1,736 (26%) |
| 4 | 78, 113 | .866 | 1,240 of 1,421 (87%) |
| 5 | 78, 113 | .931 | 1,596 of 1,736 (92%) |
| 5, 77 µm beside | 78, 113 | .926 | 1,620 of 1,736 (93%) |

At forty places on the same surfaces, drawn by lot, the median correlation of the 78 and 113 keV scans is .984 (.932 to .995). Papyrus repeats between scans nearly everywhere.

The test can't clear or condemn a mark, because its power is low:

**Table 7. Recovery of simulated strokes by contrast level.**

| Planted strokes found, by grey levels | 32 | 64 | 96 | 128 |
|---|---|---|---|---|
| 78 and 77 keV, covariance, of 26 | 1 | 4 | 12 | 21 |
| 78 and 113 keV, covariance, of 40 | 1 | 6 | 17 | 30 |
| 78 and 113 keV, correlation, of 40 | 0 | 0 | 1 | 2 |

By the registered rule, whether these places hold ink is "not answerable with this test". What stands is narrower: a high correlation at a place is no evidence for that place. Two older records agree. AI readers agreed that 541 of 809 places showed shared detail in two scans, and 137 of those matched better than every usable shifted copy†. In two reconstructions of one scan of PHerc. 125, all seven neighbouring depths beat their own controls at 29,201 of 29,445 places†.

A blind test of 28 December is more specific: on PHerc. 9B, AI readers who saw only the raw 2.4 µm scan ranked first the letter proposed from an ink map of the separate 8.64 µm scan in 24 of 78 looks at 26 views of 23 letters (31%, against 16% with the letters shuffled among these places; p = .002). The other way round, from a 2.4 µm map to the raw 8.64 µm scan, it failed (5 of 102, 5% shuffled), and a shape seen in two scans lies in the papyrus but need not be ink.

### 4.7 Two ways of taking a second look within one scan

A later depth sweep on PHerc. 172 used 21-plane windows from one acquisition. Moving the window by two voxels kept 19 of its input planes. Recurrence under that move tests whether the response depends on where the window is centred. The scan, its papyrus structure and the reader weights all recur.

A separate test used the first mesh to locate six sites, started a fresh course at each flank and asked whether both paths could be followed clear of neighbouring layers. Three of 12 starts produced direct CT samples. The other nine failed their starting checks. All three sampled courses failed the layer-clearance check, leaving zero of six sites with a usable cut from both directions. The study also required evidence that the test areas lay outside both readers' training footprints. The records could establish this for neither reader, so all 20 planned reader planes were withheld. These outcomes tell us how often the geometry could be sampled. They supply no ink verdict and add no trials to the sharp-scan acceptance rates in sections 4.1 to 4.4.

## 5. Negative results and sources of error

- **Our first claim.** "The marks are ink" had passed a rule written beforehand, a random-spot control and a wrong-side control. All three ask whether the match beats chance. None asks whether ink causes it. Our report also called the sharp scan "the independent part"; section 4.5 says why it need not be.
- **Reading faint lines on the sharp scan of PHerc. 332.** This was the purpose of the test in 4.3. It was not run, because neither model passed.
- **A volume that is not a second scan.** Two public 2.4 µm volumes of PHerc. 9B had been counted as repeat evidence. In 17 blocks (34.6 million voxels) one is a fixed multiple of the other to within one grey level: one exposure, exported twice.

## 6. Limitations

1. **The backs are assumed blank.** Greek text on the back of a Herculaneum roll is published [17]. Ink may show through. Among the 23 marks at least 0.5 mm from front ink, the canonical model accepted 12 and Hecate accepted four.
2. **Surface concentration.** Surface C contributed 27 of the canonical model’s 33 accepted back marks and 13 of Hecate’s 15. The canonical model’s lower interval limit of 0.48 only narrowly exceeded the prespecified threshold of 0.46.
3. **Only one back has been tested with two scans.** On PHerc. 332 both readings use one scan. The result held there, on a scroll for which nothing had been tuned. The sheets of PHerc. 332 and 1203 were traced by program and follow the papyrus less closely than the published surfaces of PHerc. 841, so false yeses may be commoner on them.
4. **"Known writing" is a model's map.** It comes from the same first model, which may have learned from this scroll. Both may flatter the 94%.
5. **Discs against drawn marks.** Outlines of the marks laid on bare papyrus would be a fairer reference.
6. **The back is not the front.** Fibres run differently, and teaching on blank backs is reported to quiet the back without reducing false ink on the front [18].
7. **Model dependence.** Hecate was developed from the canonical model. Their shared training history and response to the same physical features could both contribute to the overlap of accepted marks.
8. **The test without ink models** covers one scroll, in layers at a fixed distance from the traced surface, around which the papyrus wanders.

## 7. Discussion

We agree with the participant who found coarse marks on air gaps in the sharp scan [8], and add a rate on known writing and one on a back. Shifted copies [9] control for chance agreement. Our first test laid the same outlines on random spots, and passed. Such a copy moves off the structure that both models react to, so it can't show that the structure is ink.

Published false-ink rates on a blank segment at 80% recall are 26.9% for one public reader [10] and 10.4% for Reader V2 [11]. Those studies measure area. Our denominator counts marks already selected by other readers.

Hecate’s upper interval limit on the PHerc. 841 back was 0.43. The 0.46 decision threshold in Table 2 applies to the original canonical-model experiment. Hecate has no corresponding result here for the 111 PHerc. 1203 marks. Its lower acceptance on the control cannot reinstate the withdrawn claim. Both models responded more often at marks selected by the coarse readers than at random spots. With no photograph of the back, we cannot determine whether Hecate rejected more fibre artefacts or missed more ink.

Our result does not refute the complete reading of a roll [2], which rests on ink visible in the scan, on letterforms that stay the same across renderings, and on papyrologists' independent judgement.

The part without ink models repeats on papyrus what is known elsewhere: high similarity doesn't prove a correct match [7], pixels are not independent samples [19], and correlation of two maps must allow for their spatial structure [20]. False positives along papyrus fibres were already seen on a phantom in the first study of carbon ink in micro-CT [1].

A report of cross-resolution agreement should give the acceptance rates on both faces of the same sheets, their ratio and its uncertainty, and the training materials used by each model.

A subsequent test rendered the PHerc. 211 and 800 fields at fixed depths and after a CT-based shift. V3 correlation with the nominal V5 map fell from 0.836 to 0.815 on PHerc. 211 and from 0.866 to 0.852 on PHerc. 800. A half-field translation gave 0.798 and 0.863, respectively. The translated PHerc. 800 control nearly matched the nominal correlation. Correlation alone provides little evidence for precise local registration in that field.

A separate use of the PHerc. 1203 registration compared predicted papyrus surface area across the shared field. The two estimates differed by 0.50% (2,189.6 versus 2,200.5 cm²). The comparison used the same surface model on both scans, with 40 calibration boxes per acquisition. Agreement on aggregate area leaves open whether any individual mark maps to the same layer.

## 8. Conclusions

On the presumed blank back of PHerc. 841, the canonical model and Hecate accepted 65% and 29% of selected marks, respectively, compared with 7% and 2% of random spots. The canonical model’s back-control result triggered the prespecified withdrawal of the PHerc. 1203 ink claim. The concentration of accepted marks on one surface and uncertainty about writing on backs limit transfer of this rate to other scrolls. Applying the unchanged confirmation rule to coarse-reader marks on photographically verified blank papyrus would directly test its specificity.

## 9. Contributions and acknowledgements

Design, code, runs and counts: AI agents under the direction of the project lead. The project's first assistant account did the tests with ink models (24 and 25 December 2026) and the test on PHerc. 139 (22 December). The comparison of 809 places and the work on PHerc. 125 came from other AI workstreams. The AI agent that wrote this draft made the recounts and breakdowns. The follow-up analysis reconstructed the original PHerc. 841 sample and ran Hecate on 31 December 2026. No papyrologist took part.

Scans and surfaces: Vesuvius Challenge and its partners, CC BY-NC 4.0. Sharp models and reading code: Vesuvius Challenge, MIT. Reader V3 and the labels of Reader V2 (MIT) and Reader V5 (weights CC BY-NC 4.0): Domenico Russo.

## Data and code availability

**Public code, models, and datasets:**
- Review protocol and negative-control workflow: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Public changelog, benchmark archive, and formal proof receipts: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Underlying CT scans and public surface/ink volumes: [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**) and EduceLab-Scrolls (`arXiv:2304.02084`).

**Limitations on redistributed artifacts:** Raw intermediate run logs, Reader V5 weight files/output maps (**CC BY-NC 4.0**, obtained from their upstream publisher), and unpublished scroll coordinate tables are retained offline rather than redistributed in this repository. Aggregate counts, confidence intervals, and protocol definitions are reported in full above.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. Clifford Seth Parker, Stephen Parsons, Jack Bandy, Christy Chapman, Frederik Coppens, William Brent Seales. 2019. From invisibility to readability: Recovering the ink of Herculaneum. PLOS ONE 14(5), e0215775. https://doi.org/10.1371/journal.pone.0215775
2. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (preprint). https://arxiv.org/abs/2606.29085
3. Marc Lipsitch, Eric Tchetgen Tchetgen, Ted Cohen. 2010. Negative Controls: A Tool for Detecting Confounding and Bias in Observational Studies. Epidemiology 21(3), 383-388. https://doi.org/10.1097/EDE.0b013e3181d61eeb
4. Robert Geirhos, Kristof Meding, Felix A. Wichmann. 2020. Beyond accuracy: quantifying trial-by-trial behaviour of CNNs and humans by measuring error consistency. NeurIPS 2020, arXiv:2006.16736. https://arxiv.org/abs/2006.16736
5. Nikolaus Kriegeskorte, W. Kyle Simmons, Patrick S. F. Bellgowan, Chris I. Baker. 2009. Circular analysis in systems neuroscience: the dangers of double dipping. Nature Neuroscience 12(5), 535-540. https://doi.org/10.1038/nn.2303
6. Richard Henderson. 2013. Avoiding the pitfalls of single particle cryo-electron microscopy: Einstein from noise. PNAS 110(45), 18037-18041. https://doi.org/10.1073/pnas.1314449110
7. Torsten Rohlfing. 2012. Image Similarity and Tissue Overlaps as Surrogates for Image Registration Accuracy: Widely Used but Unreliable. IEEE Transactions on Medical Imaging 31(2), 153-163. https://doi.org/10.1109/TMI.2011.2163944
8. ketchupbyheinz. 2026. Scroll Survey: a First Letters workflow on a laptop, plus sheet and ink diagnostics. Software and self-reported results, GitHub, not peer reviewed. https://github.com/ketchupbyheinz/vesuvius-scroll-survey
9. Diego Lescano. 2026. vesuvius-inkcheck: the Ink Recoverability Protocol (IRP) for Herculaneum ink maps. Software, Zenodo record, not peer reviewed. https://doi.org/10.5281/zenodo.23769415
10. Erwin Nieuwlaar. 2026. ink9um-dense-native: Native ink detection, measured and hardened. Software and self-reported results, GitHub and Hugging Face, not peer reviewed. https://github.com/Nieuwlaar/ink9um-dense-native
11. Domenico Russo. 2026. Reader v2: beats every public 9 um ink model on the 116 keV First Letters scan protocol. Model, labels and self-reported results, GitHub and Hugging Face, not peer reviewed. https://github.com/DomRusso2/reader-v2
12. Domenico Russo. 2026. Reader V3: clearer letters on scrolls it has never seen (model and code). GitHub and Hugging Face, not peer reviewed. https://github.com/DomRusso2/reader-v3
13. Domenico Russo. 2026. Reader V5: whole rows of letters on sheets it was never trained on (model and code). GitHub and Hugging Face, not peer reviewed. https://github.com/DomRusso2/reader-v5
14. Domenico Russo. 2026. reader-v2-labels. Ink labels cut from machine-drawn ink maps, Hugging Face, MIT, not peer reviewed. https://huggingface.co/datasets/domenicor046/reader-v2-labels
15. Vesuvius Challenge. 2026. Hecate. Ink models for 2.4 and 9.6 um scans, Hugging Face, MIT, not peer reviewed. https://huggingface.co/scrollprize/hecate
16. Tomáš Mrkvička, Jiří Dvořák, Jonatan A. González, Jorge Mateu. 2019. Revisiting the random shift approach for testing in spatial statistics. arXiv:1911.00240. https://arxiv.org/abs/1911.00240
17. A. Tournié, K. Fleischer, I. Bukreeva, F. Palermo, M. Perino, A. Cedola et al. 2019. Ancient Greek text concealed on the back of unrolled papyrus revealed through shortwave-infrared hyperspectral imaging. Science Advances 5(10), eaav8936. https://doi.org/10.1126/sciadv.aav8936
18. Ammar-S-Malik. 2026. QuietInk: Does training an ink model on the blank backs of papyrus make it mark less false ink? Software and self-reported results, GitHub, not peer reviewed. https://github.com/Ammar-S-Malik/QuietInk
19. John H. McDonald, Kenneth W. Dunn. 2013. Statistical tests for measures of colocalization in biological microscopy. Journal of Microscopy 252(3), 295-302. https://doi.org/10.1111/jmi.12093
20. Pierre Dutilleul, Peter Clifford, Sylvia Richardson, Denis Hemon. 1993. Modifying the t Test for Assessing the Correlation Between Two Spatial Processes. Biometrics 49(1), 305-314. https://doi.org/10.2307/2532625
