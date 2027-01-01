# Correlated turn-number errors in repeated tracing of carbonized papyrus

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/05-correlated-turn-number-errors-in-repeated-tracing.tex) · [PDF](pdf/05-correlated-turn-number-errors-in-repeated-tracing.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the paired-seed turn-number evaluations (`FR20` and `WC21`) on `3,522` hand-labelled points of `PHerc. 332`, the synthetic and modern-scroll spiral tests, the `PHerc. 139` cross-program comparison, the four-scroll matched-area cut comparison, the `PHerc. 332` five-slab `HerculeX` calibration check, and the `PHerc. 1451` chart-provenance audit. One subsection from the internal draft evaluating two seeds of a surface fit on an embargoed specimen (`Section 4.2` and `Table 3`, together with its protocol description and direct cross-references) has been omitted pending organizer publication clearance through 25 June 2027. Follow-up checks remain incomplete: calibrated cross-tracer comparison on all `3,522` held points (`05.01`), regeneration of pointwise `PHerc. 139` flags against corrected turns (`05.04`), and blinded human adjudication of the 100 sampled shared errors (`05.05`, zero human verdicts) are **Partial**, while a second trace of the same input picture across the 37 original parts (`05.03`) is **Blocked**. The `WC21` checkpoint replay (`05.02`) is **Complete**.

## Abstract

Repeated fits of a scroll can assign the same turn to a patch because they follow the same sheet or because they share an error. We compared two random initializations under each of two settings of a published winding model with 3,522 hand-labelled points on 22 held-out fibres of PHerc. 332. Under the first setting, FR20, the fits assigned incorrect turns at 522 and 505 points. They failed together at 471 points, against 75 expected under independence, and assigned the same wrong turn at 466. Agreement on binary correctness had a kappa of 0.90 (95% interval over fibres, 0.87–0.93). Smoothing over 5 mm reduced errors, but 96 of the 104 and 106 remaining errors were shared. Under the second setting, WC21, the fits assigned incorrect turns at 558 and 561 points. They failed together at 517, against 89 expected, and assigned the same wrong turn at 511. A separate provenance audit on PHerc. 1451 found spatial links between training and pilot charts through intermediate charts. Agreement between fitted winding fields consequently offers limited evidence of physical correctness. Across five slabs, 1,545 held points lay within ten voxels of both HerculeX traces. Only three points had a calibrated turn in either trace, and none had one in both.

**Keywords** · turn assignment, error correlation, virtual unwrapping, fibre tracking, image segmentation

## 1. Introduction

A Herculaneum roll is one papyrus sheet wound into many turns and carbonized. To unwrap it from X-ray computed tomography (CT), every traced point needs the right turn. Sheet switches and merged sheets are named as the main geometric bottleneck of a recent complete unwrapping [1] and as open problems by the organisers of the Vesuvius Challenge [2].

Without an answer key, tracers are checked by agreement. The meshes in [1] are built from the consensus of patches that share one surface prediction. One public tool certifies a turn count when three counts from one prediction agree [3]; another asks for agreement in two places [4]. On one slice, one contest tool scored 0.050 against the truth where its own consistency score was 0.670 [5], and the benchmark that showed this notes that correlated errors cancel in relative scores [6].

Knight and Leveson tested whether independently written programs fail independently [7]. Error consistency measures whether two deciders err on the same items [8]. Correlated errors have been measured for language models [9], and overlap between training methods for networks [10]. In connectomics, a consensus of five segmentations keeps a merge error only when all inputs share it [11]. Disagreement of training runs has also been used to estimate error [12], and ensemble spread to estimate uncertainty [13].

We measured how often two fits assigned the same incorrect turn to points on hand-traced fibres, how much joint error persisted along a fibre, and whether disagreement could locate those errors. Additional comparisons on other materials examined how the result depended on sharing a model, an image or a reference. We found no earlier published count of joint turn-number errors against hand-traced papyrus.

## 2. Data

A *turn* is one winding of the sheet. A *fibre* is a papyrus fibre followed by hand in the scan; its *hand number* is the turn that the annotators gave it. At a *sheet change* a trace leaves its sheet for a neighbouring one. In a *surface prediction* a trained model marks sheet surfaces. The *gap field* is another model output, high on a sheet and low between sheets. *Seeds* are runs of one program that differ only in their random start.

- **PHerc. 332:** scan of 2.399 µm voxels at 78 keV. The organisers publish a spiral fit of the whole roll (run FR20, two seeds), made with public code [14]. It used 172 hand-traced fibres (20,930 points). Another 22 (3,522 points, about 0.5 mm apart) were kept out.
- **Synthetic spirals:** 48 cross-sections with known turns, made from the texture of a modern carbonized scroll [15].
- **PHerc. 139:** scan of 9.362 µm voxels, with the organisers' 37 numbered turns, traced under human guidance.
- **PHerc. 1299, 1451, 1545, 332:** traced at 9.4 to 9.6 µm by the public tracer HerculeX [16], once from the surface prediction and once from the gap field. The known surfaces are ATLAS-30K patches [17]. Their maker calls the labels estimated and names neither the program nor the prediction behind them, which may be the same.

## 3. Methods

**A. Two seeds, PHerc. 332.** The fitted value at each point is rounded to a whole turn and compared with the hand number; if they differ, the point is wrong. A miss of just over half a turn at a single point counts, so a wrong point is not the same as a sheet change. The expected number of shared errors is the product of the two error rates times the number of points. Cohen’s kappa compares observed agreement on binary correctness with the agreement expected from the marginal error rates. Because points on a fibre share a local surface, we obtained 95% uncertainty intervals by resampling complete fibres, with 10,000 draws for the primary comparison and 4,000 in Table 2. The count dates from 3 December 2026 and had no pass mark.

For the second setting, WC21, we replayed each public frozen checkpoint independently on CPU with the same 3,522 held coordinates. We rounded the fitted ordinal and compared it with the manual integer turn, as for FR20. Before scoring that comparison, we verified the published counts of evaluated, incorrect, rejected, nonfinite and out-of-range observations, and the record total, separately for all 22 fibres in each seed.

After inspecting the main counts, on 28 December we recalculated the expected overlap within fibres and short stretches, smoothed the fitted values using a running median before rounding, and compared radial departures of hand points and fits from the midpoint of adjacent points. We also counted errors conditional on seed agreement and measured the lengths of consecutive error runs on each fibre. A retrospective selection analysis asked which score located the most shared errors when a quarter of the points on each fibre could be inspected.

**B. Nine solutions, synthetic spirals.** One tracker solves each cross-section once and eight more times on slightly changed pictures. It answers if all nine agree at the end of a full turn and on 80% of the way. The mark, at most 10% of answers wrong, was committed on 22 December at 08:01 UTC, the results at 10:01.

**C. Different programs, one picture, PHerc. 139.** A small follower traces the surface prediction rows first, columns first and at half resolution. A link of HerculeX is flagged when the three traces agree and lie more than 4 voxels away. The mark was to catch 50% of wrong links with at most 5% false flags and to beat the best simple measure clearly, on two scrolls; on the second (an embargoed specimen omitted here), no wrong link could be confirmed. The rule states that it was frozen on 23 December before any test area was opened; its first commit is of 24 December. Development areas had shown a catch rate of 15%.

**D. One program, different pictures.** Where neighbouring points of the first trace lie on no common piece of the second, the surroundings are cut out. The two settings were chosen on PHerc. 814 only. A step is 40 voxels (0.4 mm) along a known patch. If the trace ends more than 6 voxels off, a program reads the raw scan and decides which side left its sheet. We count, at the trace's fault, changes to another traced sheet and all other departures except small shifts (under 10 voxels, no other traced sheet nearer). The rule was committed before counting (27 December, 22:37 UTC; windows moved 22:47; results 23:04). Its mark concerned cutting followed by rejoining and was not met as a whole; the comparison used here had none.

**E. Checking which charts a fit shares.** A later PHerc. 1451 study trained two variants of a geometry model, both using the same nine charts. We compared the CT blocks used by those nine training rasters with the blocks used by twelve pilot rasters. A second audit covered the full published bounds of each chart, with a 15-voxel margin. Charts were linked if they intersected the same block of 128 voxels a side. Links through other charts counted. This audit used catalogue records alone.

## 4. Results

### 4.1 Repeated seeds under two fitting settings, PHerc. 332

**Table 1. Joint errors at 3,522 points on 22 fibres (95% ranges over fibres)**

| | Hand turn number | Corrected at the angle cut |
|---|---|---|
| Wrong, seed 1 | 522 (14.8%; 10 to 21%) | 498 (14.1%; 10 to 20%) |
| Wrong, seed 2 | 505 (14.3%; 10 to 20%) | 488 (13.9%; 10 to 20%) |
| Wrong in both; same wrong turn | 471; 466 (98.9%; 97.6 to 100%) | 453; 449 (99.1%; 97.7 to 100%) |
| Expected if independent | 75 | 69 |
| Kappa | 0.90 (0.87 to 0.93) | 0.91 (0.87 to 0.94) |
| Seeds differ | 90 (2.6%; 1.6 to 3.6%) | 84 (2.4%; 1.5 to 3.4%) |

The second column is the publisher's scoring, which allows for the place where the angle passes zero. † marks a figure that rests on a written report alone; all others were recounted or read in raw tables.

Under independent assignment from the observed wrong-turn distributions, the seeds would name the same wrong turn in 47% of their joint errors. The error rate is 5.7 times the disagreement (4.3 to 8.2). Where the seeds agree, 466 of 3,432 points are still wrong (13.6%; 9.3 to 19.3%), against 14.8 and 14.3% for one seed alone. Conditioning on agreement reduced the observed error rate by at most 1.2 percentage points relative to either fit alone.

**Local variation in difficulty.** Independence within each fibre would give 127 shared errors, and within stretches of 5 points (2 mm) 218. We observed 471.

**Most errors are local.** The two seeds miss the hand number by nearly the same amount at each point (correlation 0.98). The median miss is 0.20 turns, the median difference between seeds 0.03. Shared errors miss by 0.69 turns in the median, and 118 of 471 by less than 0.6 (seed 1). No fibre is off by half a turn in its median. Of the 522 wrong points of seed 1, 272 stand alone along their fibre, and the longest run is 13 points (6 mm).

**Table 2. Errors that last along the fibre**

| Running median | Wrong, seeds 1 and 2 | Both; same turn | Fibres | Expected | Kappa | Differ |
|---|---|---|---|---|---|---|
| none | 522, 505 | 471; 466 | 22 | 75 | 0.90 (0.87 to 0.93) | 90 |
| 5 points, 2 mm | 187, 177 | 159; 154 | 14 | 9.4 | 0.87 (0.78 to 0.92) | 51 |
| 11 points, 5 mm | 104, 106 | 96; 96 | 7 | 3.1 | 0.91 (0.80 to 0.96) | 18 |
| 21 points, 10 mm | 63, 67 | 57; 57 | 5 | 1.2 | 0.87 (0.62 to 0.97) | 16 |

Median smoothing over 5 mm removed about four fifths of the pointwise errors. The two fits still shared 96 of the 104 and 106 remaining errors.

**The hand trace is a shared input too.** From point to point the hand traces bend by 39 µm in the median, towards or away from the centre, and the fitted value follows (correlation 0.68; 0.63 to 0.74). A bend along the sheet, the control, does nothing (-0.04). Either the sheet is uneven and both fits are too smooth, or the hand points are uneven. The two explanations have the same consequence for the comparison between seeds, and the available labels do not distinguish them.

**Agreement does not find the shared errors.** With a quarter of the points set aside, a random choice catches 123 of the 471, the points where the seeds differ 114, closeness of the two values 126. The distance of one seed's value from its rounding limit catches 205 or 219. Where the seeds agree and both lie within 0.25 of a whole turn, 130 of 2,096 points are still wrong (6.2%; 3.6 to 10.5%).

**Coverage of an independent tracer and preparation for blinded review.** We located both archived HerculeX trace crops in the coordinate system of the 3,522 held points. At a radius of ten 9.6 µm voxels, 175 points had nearby support in the surface-prediction trace, 173 in the gap-field trace and 173 in both, distributed over five fibres. We then sought an absolute turn calibration using the publisher’s separate training set of 20,930 anchors on 172 fibres. For each crop we fitted the sign and integer offset of the local turn number to nearby training anchors, weighting each fibre equally. Between 309 and 362 anchors on 28–30 fibres supported each fit, but the best training accuracy ranged from only 26.2% to 30.1%. In a follow-up we fitted separate offsets and signs for individual trace components, requiring at least three training fibres and at least 80% mean accuracy across leave-one-fibre-out tests. Five surface-prediction components and three gap-field components had sufficient training coverage. None passed the accuracy criterion. The 173 spatial matches therefore yielded no absolute turn comparisons on held fibres.

**Extension to five complete slabs.** We repeated this calibration with both recovered traces across all five slabs of the PHerc. 332 study window. Within the same ten-voxel radius, 1,557 of the 3,522 held points had a nearby surface-prediction vertex, 1,582 a gap-field vertex and 1,545 both, spanning 16 fibres. Whole-slab calibration accuracy ranged from 20.8% to 37.9% on the training set. One of 35 eligible components in the first trace and one of 33 in the second passed the fibre-wise validation threshold. Their unambiguous predictions covered two held points and one held point, respectively. All three predictions were wrong. No held point had a calibrated prediction from both traces. The higher spatial coverage therefore still permits no comparison of joint turn errors.

**Blinded review sample.** For separate blinded review of the two winding fits, we ranked the 471 jointly incorrect observations by a fixed hash of their fibre and point indices, then selected the first 100. The sample spans 19 fibres, with 1–11 points per represented fibre. The fits named different incorrect turns at one sampled point. Human adjudication is pending.

**Second fitting setting.** Against the same absolute hand turns, the two WC21 seeds were wrong at 558 and 561 points. They failed at the same 517 points, compared with 89 expected from the product of the marginal error rates, and assigned the same wrong ordinal at 511 of the joint errors (98.8%). Under the publisher’s phase-adjusted criterion each seed was wrong at 534 points, and 495 errors were shared. From the published per-fibre marginal counts alone, between 6 and 516 shared errors were possible. Replaying the checkpoints identified the observed overlap inside that interval. The absolute-target overlap was larger than the 471 observed under FR20, but the two settings share the model family, winding reference and evaluation points.

### 4.2 Nine agreeing solutions, synthetic spirals

**Table 3. Answers given when all nine agree (mark missed)**

| Kind of spiral | Starts | Answered | Wrong | Wrong at the end |
|---|---|---|---|---|
| Turns apart | 29 | 14 | 2 | 0 |
| Touching in places | 22 | 11 | 3 | 0 |
| Interrupted | 18 | 9 | 1 | 1 |
| Long contact | 25 | 10 | 7 | 2 |
| All | 94 | 44 | 13 (30%; 16 to 44% over cases) | 3 |

A path is wrong if it runs inside the neighbouring turn for 5 degrees or more where all nine agree. By the milder rule of the nearest line, 4 of 44 are wrong. The key is exact, so labels cannot cause these errors. On 22 real cross-sections of the same modern scroll the rule did better but missed its mark there too: 2 of 27 answers were wrong (7.4%; mark 5%).

### 4.3 Different programs, one picture, PHerc. 139

The detector missed its prespecified sensitivity target. It flagged 778 of the 5,266 links that differ from the published turns (14.8%; 6 to 29% over 16 areas; 9.0% without the best area) and 3,351 of 824,239 right links (0.41%). Of all flags 19% were real (7 to 31%). It did not clearly beat the best simple measure†.

**The key is part of the problem.** At 408 places where one published turn should pass into the next (34 pairs, 12 heights), 285 lie on the same sheet, 43 do not, 29 are unclear and 51 do not overlap. One turn repeats its neighbour, as users had reported to the publisher in August, and one whole turn is missing. Where HerculeX and a published turn part ways, the raw scan supports the trace in 54%† of places, the published turn in 19%† and neither in 27%†. An unknown share of the 5,266 links are therefore faults of the key.

**Reconstruction check.** We tested whether the surface-prediction inputs could be regenerated independently from the public volume. All ten development blocks matched their archived byte lengths and SHA-256 digests. The original pointwise flags for the 16 evaluation areas were stored separately. Reproducing development inputs does not recover the correspondence between flags and corrected turns. The 14.8% estimate therefore applies to the original reference only.

### 4.4 One program, different pictures

**Table 4. Sheet changes in 100 steps, at equal area (largest sheets of the first trace)**

| Scroll | Area, cm² | First trace | After the cut | Left | Traced area given up |
|---|---|---|---|---|---|
| PHerc. 1299 | 1,536 | 1.324 | 0.324 | 24% | 32% |
| PHerc. 1451 | 795 | 0.848 | 0.313 | 37% | 19% |
| PHerc. 1545 | 1,025 | 1.175 | 0.397 | 34% | 34% |
| PHerc. 332 | 596 | 0.566 | 0.322 | 57% | 16% |

Each rate rests on 155,212 to 1,212,349 steps. The raw-scan program classified 85–94% of its controls correctly. The archived uncertainty estimates apply to the procedure after rejoining, for which the 95% interval for the change lay below zero on all four scrolls. The lower rates after cutting are consistent with excluding regions where the two traces disagree. The measurements do not identify how many individual errors the traces share because cutting changes which steps remain eligible.

We recovered both input traces on all five PHerc. 332 slabs. Before rejoining, the uncut and cut areas were 706.9 and 596.2 cm². This independent recount reproduced the 16% area loss reported in Table 4. To study whether step selection changed the comparison, we also examined a cube of 512 voxels per side at one slab boundary on PHerc. 332. Across the four procedures and an additional cut based on the gap field, 17,763 directed reference steps had exactly one match under every procedure. The original trace and the two-trace cut followed by joining disputed precisely the same 578 of these steps. The scan judge attributed an estimated 0.666 and 0.573 changes per 100 common steps to the original and the rejoined cut, respectively, when shifts were excluded. The difference was smaller than on the separately selected steps (1.130 and 0.622 per 100). This comparison is conditional on survival through both cuts. It cannot measure how often discarded steps were true switches or establish the effect of repeating a trace on the same image.

### 4.5 Spatial links between development charts

None of the nine training rasters directly shared a block with a pilot raster. Yet adding the full bounds of 84 further charts made a chain of shared blocks from each of the nine to a pilot, even without using chart identifiers. All 84 additions reached a pilot as well. Thus changing the footprint and the roster changed what counted as a separate training example. The two fitted models now count as retrospective. The audit found a possible connection in their sources. Its boxes may contain empty space, and it supplies neither a shared vertex nor a count of shared mistakes. It gives no evidence of contamination on PHerc. 1299, the separate scroll on which the models had been compared.

## 5. Negative results and sources of error

- An early reading took joint changes of number along a fibre as alarms for sheet switches. It is withdrawn: the file holds no known switch, since all 27 changes in the hand numbers are the angle passing zero.
- The tracer's own confidence is no guard: on one part of PHerc. 814, the scroll with the weakest key, about nine in ten sheet changes crossed links it holds strong†.
- On PHerc. 332 an earlier, simpler cut where the gap field is low did as well as the second trace (0.60† and 0.61† changes in 100 steps by an older count), with less area kept.

## 6. Limitations

1. **Limited coverage by a different tracer.** The two HerculeX traces yielded calibrated turns at two held points and one held point, respectively. All three were wrong. With no point covered by both calibrations, we could not estimate how often the traces shared an error.
2. **A wrong turn on PHerc. 332 is mostly a local miss of more than half a turn,** not a lasting change of sheet. Our main count says how errors are shared, not how often a fit leaves its sheet.
3. **Faults of the key count against both runs.** A turn skipped or misnumbered by an annotator affects both fitted runs together.
4. **One scan each.** The ranges do not cover differences between scrolls. The 22 fibres come from the annotators whose other fibres trained the fit.
5. **A different picture is not an independent one.** Both pictures are model outputs of one scan. The control, a second trace of the same picture through the same cut, is missing.
6. **Transfer.** Nothing was tuned for A. The cut of D, tuned on PHerc. 814, lowered the changes on four others.
7. No person has checked a disputed place.

## 7. Discussion

In sheetwalk, a second reading of the same prediction lets 37% of the wrong numbers through, 61 to 74% on fibres [18]. Henderson notes that a spiral fit can wander between two true turns when its inputs conflict [14], which fits the local errors seen here.

Agreement does work under narrower conditions: 99.62% right at 70% coverage, with no gain in a harder band [3]; 1,712 of 1,713 at 31% coverage [4]; 99.9% of 6,301 pairs where two programs agree and every step is certified [18]. These are the tools' own published figures, reported for relative counts with the right to abstain. Ours concern absolute numbers, or turns in contact.

The use of disagreement as an estimate of error, shown for deep networks [12], does not carry over to our main test, where it is too low by a factor of nearly six.

Two outside tools also find slips in the published turns of PHerc. 139: one corrects ten turns [19], the other puts 30.5% of point pairs on different sheets by its own judge [20]. We have not compared our counts with the corrected turns.

A report of agreement should name the program, picture, training labels and test points that the runs share. For sheets cut from one scan, it should also give the footprint and the roster used to look for overlap.

A follow-up on two published turns of PHerc. 172 used reciprocal proximity and adjacent-layer spacing to examine an apparent duplicate. The overlap estimate ranged from 3.90 to 3.92 cm². A display can count that area once while retaining both tracings where they diverge. This geometric comparison supplies no independent fibre labels, and we excluded it from the error counts.

## 8. Conclusions

Across two settings of one winding model, paired fits assigned the same incorrect turn at 466 and 511 held-out points, respectively. Shared error persisted after smoothing over 5 mm, although most individual errors were local. A second fit of the same model consequently offers little assurance about the absolute turn at an agreed point. Testing whether this overlap persists across models requires a different tracer with reliable turn calibration across the same hand-labelled fibres.

## 9. Contributions and acknowledgements

Artificial intelligence agents under the direction of the project lead did the work. One group compared the seeds on 3 December 2026, another made tests B, C and D on 22 to 27 December, and the added checks came with this draft.

Upstream: scans, fibres, labels, published turns, gap field and winding fits by the Vesuvius Challenge and its annotators (open data CC BY-NC 4.0; data server under its own licence); spiral code by Paul Henderson (MIT); surface prediction by the winners of the organisers' detection contest (treated as CC BY-NC 4.0); HerculeX by Adam Betka (MIT); ATLAS-30K by Qualzz20 (MIT). Mandatory upstream citation: **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084` [21]).

## 10. Data and code availability

**Public code and datasets:**
- Cut-and-rejoin and turn-analysis utilities: [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin).
- Public changelog, companion preprints, and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- External public data and software referenced in this study: Vesuvius Challenge scans, winding fits, and kept-out fibres (**CC BY-NC 4.0**; data server under its own licence), HerculeX [16], ATLAS-30K [17], and the modern carbonized scroll [15].

**Archive completeness, exclusions, and scope:** The original `PHerc. 139` pointwise comparison and the step tables behind `Table 4` were unavailable, preventing direct replay of those historical tables. All ten public `PHerc. 139` development blocks matched archived byte lengths and SHA-256 digests. Figures marked `†` rest on written project reports alone. Raw intermediate run logs, replay scripts, checkpoint audit bundles, and points or labels from the organisers' data server (which cannot be redistributed without written approval) are retained offline. One embargoed-specimen subsection from the internal draft (`Section 4.2` and `Table 3`, together with its protocol item and direct references) has been omitted pending organizer publication clearance through 25 June 2027.

**Data attribution & license:** Scroll-derived data and measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [21].

## References

1. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2, 23 Nov 2026). https://arxiv.org/abs/2606.29085
2. Vesuvius Challenge. 2026. Open Problems: Why Reading Every Herculaneum Scroll Is Still a Challenge. scrollprize.org, last updated 14 October 2026. https://scrollprize.org/2026_open_problems
3. Jashanjot Singh Gill, Nhat Nam Tran. 2026. vesuvius-scrolling: certified automatic winding constraints (PCU) and TRACE. GitHub repository. https://github.com/Jashann/vesuvius-scrolling
4. 85500. 2026. Winding Consensus. GitHub repository (MIT), created 12 December 2026. https://github.com/85500/winding-consensus
5. Joseph Balmaceda (abundantjoe). 2026. winding-sync: automatic relative winding constraints from CT, reconciled by L1 integer synchronization. GitHub repository (MIT). https://github.com/abundantjoe/winding-sync
6. Paulo Sergio Camillo (pscamillo). 2026. constraint-gauge: calibration benchmark for winding constraint generators. GitHub repository (MIT). https://github.com/pscamillo/constraint-gauge
7. John C. Knight, Nancy G. Leveson. 1986. An experimental evaluation of the assumption of independence in multiversion programming. IEEE Transactions on Software Engineering SE-12(1), 96-109. https://ieeexplore.ieee.org/document/6312924/
8. Robert Geirhos, Kristof Meding, Felix A. Wichmann. 2020. Beyond accuracy: quantifying trial-by-trial behaviour of CNNs and humans by measuring error consistency. NeurIPS 2020. https://proceedings.neurips.cc/paper_files/paper/2020/file/9f6992966d4c363ea0162a056cb45fe5-Paper.pdf
9. Elliot Myunghoon Kim, Avi Garg, Kenny Peng, Nikhil Garg. 2025. Correlated Errors in Large Language Models. ICML 2025, PMLR 267, 30038-30066. https://proceedings.mlr.press/v267/kim25e.html
10. Raphael Gontijo-Lopes, Yann Dauphin, Ekin D. Cubuk. 2022. No One Representation to Rule Them All: Overlapping Features of Training Methods. ICLR 2022 (arXiv:2110.12899). https://arxiv.org/abs/2110.12899
11. Peter H. Li, Larry F. Lindsey, Michal Januszewski, Zhihao Zheng, Alexander Shakeel Bates, Istvan Taisz et al. 2019. Automated Reconstruction of a Serial-Section EM Drosophila Brain with Flood-Filling Networks and Local Realignment. bioRxiv 605634. https://doi.org/10.1101/605634
12. Yiding Jiang, Vaishnavh Nagarajan, Christina Baek, J. Zico Kolter. 2022. Assessing Generalization of SGD via Disagreement. ICLR 2022 (arXiv:2106.13799). https://arxiv.org/abs/2106.13799
13. Balaji Lakshminarayanan, Alexander Pritzel, Charles Blundell. 2017. Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles. NeurIPS 2017 (arXiv:1612.01474). https://arxiv.org/abs/1612.01474
14. Paul Henderson. 2025. Virtually Unrolling the Herculaneum Papyri by Diffeomorphic Spiral Fitting. arXiv:2512.04927; WACV 2026. https://arxiv.org/abs/2512.04927
15. Douglas Seiler, Jacob Michael LaManna, Michael McOsker, David Kreimer, Michael Cyrus Daugherty, Jens Dopke. 2024. Modern recreation of carbonized Herculaneum scroll with lead containing ink for X-ray imaging and reading experiments. NIST Public Data Repository, doi 10.18434/mds2-4227 (stored copy of the page shows version 1.0.0). https://data.nist.gov/od/id/mds2-4227
16. Adam Betka. 2026. HerculeX: virtual unwrapping of Herculaneum scrolls from X-ray CT. GitHub repository (MIT). https://github.com/adambetka2/HerculeX
17. Qualzz20. 2026. ATLAS-30K. Hugging Face dataset (MIT). https://huggingface.co/datasets/Qualzz20/ATLAS-30K
18. musicowololo-source. 2026. sheetwalk: the windings of a whole Herculaneum scroll, each as one flat, numbered surface. GitHub repository (MIT), created 23 December 2026. https://github.com/musicowololo-source/sheetwalk
19. cwklurks. 2026. layerslip: find sheet switches in a traced surface and undo them. GitHub repository (MIT), created 25 December 2026. https://github.com/cwklurks/layerslip
20. Pray Simanjuntak. 2026. OneSheet. GitHub repository. https://github.com/praysimanjuntak/onesheet
21. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales. 2023. EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
