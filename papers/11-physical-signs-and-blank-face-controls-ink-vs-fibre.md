# Physical signs and blank-face controls for distinguishing ink from fibre in Herculaneum papyri

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/11-physical-signs-and-blank-face-controls-ink-vs-fibre.tex) · [PDF](pdf/11-physical-signs-and-blank-face-controls-ink-vs-fibre.pdf)*

> **Public Preprint Scope Note:** This public preprint presents the roughness, bright-layer, depth/endpoint, back-based calibration (including paired whole-sheet and occupied-square intervals for back scaling alone), and reconstructed `PHerc. 841` mark-strength analyses. Five planned follow-up checks remain `Blocked`: held-back known-writing roll pieces for a new two-error transfer test remain unreleased; no `46` additional paired false-mark squares or native cubes were recovered for a `60`-square `PHerc. 500P2` check; no second distinct photographed front registered by local fibre landmarks was available; no local matched `1.13 µm` `PHerc. 814` CT region with verified outlines was available for roughness; and no complete paired five-offset `Reader V5` stack was recovered for the fading test. One embargoed-scroll subsection from the internal manuscript (former Section 4.6) has been omitted pending organizer publication clearance through 25 June 2027.

## Abstract

Ink detectors can mark papyrus fibres as writing. We tested whether physical structure in X-ray computed tomography could distinguish ink from false marks, and whether calibration against a sheet’s back improved stroke recovery. On the photographed front of PHerc. 500P2, the roughness contrast under ink was −0.60 grey levels (95% interval −0.97 to −0.23). A planted increase in roughness was detected on 49 of 50 outlines at the tested six-grey-level amplitude. A thin bright layer appeared beneath marks on bare papyrus as well as on ink. In a separate depth check, 442 of 3,393 observations separated two predicted foci, but none met the local intensity-polarity requirement. On PHerc. 841, with false-positive area capped at 1% on both faces, back-based calibration recovered 59.5% of reference stroke length, compared with 49.4% for a common cutoff. On photographed fragments the corresponding values were 33.7% and 49.1%. At matched back coverage, scaling by each sheet’s back alone increased mean recovery on PHerc. 841 by 2.95 percentage points (95% sheet-resampled interval −5.76 to 10.22). Matching false-positive area on the front alone removed the PHerc. 841 gain. The tested structural signs lacked specificity on the photographed front, and the advantage of back-based calibration depended on the error criterion and specimen. Model-derived reference strokes limit transfer of the roll result.

**Keywords** · ink detection, papyrus fibres, tomography, specificity, paired comparisons

## 1. Introduction

Carbon ink has low contrast in X-ray computed tomography (CT) of Herculaneum papyri, and learned detectors can amplify structures in the papyrus [1, 2]. Early work documented false marks along fibres [1]. The Vesuvius Challenge later reported that some models amplified cracks and bright spots [3].

In 2015 letters were claimed from ink relief [4]. Optical height maps of three opened papyri show no general relief or roughness under ink [5]. One participant found ink brightness near neutral, with a sign that differs between rolls [6]. Another found that texture cues fall across fragments (area under the curve .60 to .55) and depth profiles keep .60 to .62 [7]. Of a third's five checks only a reversed reading, used to reject, and a size rule held [8].

The other route is papyrus without writing. The share of a blank segment marked at 80% recall is a public test [6, 9, 10]. Teaching on blank backs quiets the back but not the false ink in front [11]. Margins that an edition leaves blank are a control too [12]. The statistics are known: decoys [13], ranks among reference cases [14], a null taken from the data [15].

We examined two questions left open by the cited studies. Can a structural sign distinguish photographically verified ink when its sensitivity to an imposed signal is known? Can marks on presumed blank backs estimate the false fraction among marks on the front of another roll?

## 2. Data

A *sheet* is a traced layer of papyrus. We call the face identified as the written side the *front*. The *back* map is obtained by reversing the order of the sampled CT layers. This operation changes the inputs to the reader and does not independently establish where ink is present. A *reader* maps the CT data to ink scores between 0 and 1. A *mark* is a connected region on this score map.

**Table 1. Papyrus specimens, reference labels and use in each analysis.**

| Papyrus | Scan | Answer key | Use |
|---|---|---|---|
| PHerc. 500P2, opened front | 2.215 µm, 111 keV | infrared photograph | test of roughness and bright layer |
| PHerc. 9B, 139, 1667 | 2.4 µm; 77, 78 and 78 keV; 1667 also 1.129 µm, 59 keV | published labels made from ink maps | roughness carried over |
| PHerc. 814, nine sheets | 9.362 µm, 113 keV | public model's map of a sharper scan | four sheets chose the recipe; strength score set here |
| PHerc. 841, three sheets | 9.366 µm, 113 keV | public model's map of a separate 2.4 µm scan | test of recipe and score |
| Five fragments from three opened papyri (PHerc. 51 and two companion photographed fragments; see Paper 04) | 9.362 µm grid, energy not recorded | infrared photographs | test of the recipe |
| 25 further scrolls and pieces | read at 8.6 to 9.6 µm | none | score applied |
| PHerc. 172 | 7.91 µm, 53 keV | preliminary public readings | depth limits; an example of a back that isn't blank |

Figures marked † rest on a written report, not on a raw table we opened. One additional embargoed scroll contributed the roughness sign calibration and part of the strength-score weights in the internal manuscript; its dedicated subsection is omitted here pending organizer publication clearance through 25 June 2027.

**Readers.** The author of Reader V3 and Reader V5 [16, 17] reports that neither model trained on PHerc. 841. One of V5’s listed data sources includes pieces of this roll, so we could not independently verify its exclusion. Both models trained on parts of PHerc. 814. The available records suggest that only V5 trained on tracings of the five fragments. Both models used machine-generated ink maps, derived from finer scans for five of six papyri [18]. V5 also used hand labels.

**Reference standard on closed rolls.** "Known strokes" on 841 and 814 means the published ink map of a sharper scan, not a photograph. In a companion draft the model that redraws 841's map says yes to 33 of 51 strong marks on the back of 841 (65%, 48 to 80), where no writing is known, if 30% of a mark's area is asked. At half the area, the limit used below, it is 22 (43%). One surface gives 27 of the 33. The other public model for sharp scans was built from this one, so it is no second key. The teaching manifest [18] names the canonical recipe in 66 of 70 map paths. Neither the manifest nor the text fields in those TIFF headers identify the exact weights. Shared training targets could therefore account for some agreement with the key. Acceptance was weak evidence for ink in that comparison, and rejection was more informative.

## 3. Methods

**Roughness.** The size of the brightness change between neighbouring cells of about 9 µm, averaged from 2.4 to 12 µm inside the papyrus face. The contrast is the value inside a stroke, minus bare papyrus .10 to .40 mm away, minus the mean of the same outline moved to 200 bare places. Sign and depth were fixed on the calibration roll and not refitted. The published label of 500P2 lies beside the CT by a median .23 mm, so each letter was moved to where two public ink maps draw it. A second placement used fibres on bare papyrus only. For sensitivity, uneven brightness was planted on bare papyrus before the face was searched.

**Bright layer.** Brightness 4.8 and 9.6 µm inside the face minus brightness 16.8 µm inside, along a mark, against bare papyrus. A mark of an ink map counts as false if all of it lies .5 mm or more from any ink, label or dark place of the photograph.

**Paired face and depth check.** A later experiment probed V5 at two estimated faces of a sheet on PHerc. 172 and 343. Two interval estimates learned on simulated material had to agree, and both 21-plane samples had to contain measured CT throughout. Each predicted focal position was returned to the same depth axis, with the sign reversed when the input layers ran backwards. This was a check on whether a low score at the other endpoint could identify a blank back.

**Fading with depth.** Mean score of Reader V3 at five depths, 4 voxels apart. The limits let 90% of the known letters of PHerc. 172 pass.

**Mark strength and estimated false fraction.** A mark covers at least 0.35 mm² with a mean reader score of at least 0.5. Its strength is d = 11.28 V3 + 8.86 V5 + 0.15 ln(area in mm²) − 12.39. For a given strength, a scroll-specific logistic fit estimates the number of back marks relative to front marks, capped at 1. The protocol labels values at most 0.20 “ink likely” and values at least 0.60 “no better than the back’s marks.” Strength determines the ranking within each scroll. Interpreting the ratio as a false fraction assumes the backs represent false marks on the front.

**Back-based calibration.** The mean of both readers in log odds, plus a filter for lines .5 mm wide and 1 mm long, each in units of the centre and spread of the same sheet's back. Strong seeds are kept and grown down to a lower cutoff.

**Choosing cutoffs.** We counted a reference stroke as recovered along the portion of its centreline lying within 0.075 mm of predicted ink. We measured false-positive area on the nominally blank front, at least 0.5 mm from reference ink, and on the entire back. Each sheet had equal weight. For each method we selected the lowest common cutoff at which both group means were at most 1.0%.

**Uncertainty.** For physical contrasts, we estimated t intervals across 5 mm squares. For comparisons between cutoffs, we resampled 1 cm squares with cutoffs held fixed. For a separate comparison isolating the scaling step, we used the archived thresholds at matched back coverage. We subtracted each back’s median log odds from both faces and divided by its standard deviation. We compared the result with the unscaled mean log odds, with no line filter or region growing in either arm. We calculated paired percentile intervals over all ordered resamples of whole sheets with replacement and over 20,000 resamples of occupied 1 cm squares. The former weights sheets equally and the latter weights each unit of stroke length equally. Both condition on the original cutoffs. Wilson intervals for proportions of marks treat neighbours as independent and therefore understate uncertainty.

**Table 2. Decision thresholds and timing.**

| Test | Pass mark | When fixed |
|---|---|---|
| Roughness on 500P2 | confirmed if the range lies above 0 and half of the strokes pass their own 5% limit; "not confirmed" also needs a planted film to be seen | 22 Dec 2026, 07:27 UTC, before a CT layer was opened. The placement was changed at 09:02, after first results near zero. The final figure isn't blind |
| Bright layer at false marks | under a quarter of the value on ink is specific, half or more is not | 22 Dec, 09:36, before the run |
| Strength score on 841 | rank value .70; guessed false share within .15; two marks on the words | committed 24 Dec, 11:42; result 11:52 |
| Fading added to the score | .02 more in rank value | committed 24 Dec, 11:51 |
| Recipe on 841 | more strokes than one cutoff at equal false ink on the back | rule 24 Dec, 07:22, test 07:29 by file times; both committed 07:33 |
| Both errors at once | 3 points more, range above 0, on 841 and on the fragments; one of the two is "in part" | 27 Dec, 23:06; result 23:20 |

The false-mark test of fading, the splits in 4.4 and the counts of 28 December came after first results.

## 4. Results

### 4.1 Roughness is absent under photographed ink

**Table 3. Surface roughness and contrast at photographed strokes.**

| PHerc. 500P2 | Strokes / letters / squares | Contrast, grey levels (95%) | Beyond own 5% limit |
|---|---|---|---|
| **Ink, letters placed by two ink maps** | 39 / 23 / 17 | **-0.60 (-0.97 to -0.23)** | 1 |
| Ink, letters placed by fibres alone | 45 / 29 / 22 | -0.27 (-0.72 to 0.17) | 0 |
| Ink, the 8 letters where both placements agree | 14 / 8 / 6 | 0.14 (-0.86 to 1.14) | 0 |
| Label as published | 61 / 34 / 23 | -0.31 (-0.65 to 0.03) | 1 |
| Control: outlines shifted or mirrored | 112 / 83 / 70 | 0.04 (-0.17 to 0.26) | 6 |
| Planted unevenness, 3 grey levels | 50 outlines | 0.95 (0.67 to 1.23) | 16 |
| Planted unevenness, 6 | 50 outlines | 3.54 (3.29 to 3.79) | 49 |
| Planted 7, outline .2 mm beside it | 193 positions | 3.04 (2.86 to 3.22) | 176 |
| Planted 7, outline .3 mm beside it | 191 positions | 1.82 (1.62 to 2.02) | 108 |

On the calibration roll the contrast was +4.8. On 500P2 no placement gives a clear rise, though such a film would have shown. The fall is clear only with letters placed by ink maps and is as large 24 to 36 µm inside the face, where no ink lies, so it isn't a reversal. Fibres and maps differ by a median .2 mm and up to .7 mm, more than the planted test covers.

On PHerc. 9B, 139 and 1667 the expected sign appears at 20 of 63 marked letters or windows (5 of 7, 4 of 7, 6 of 21, 3 of 19, 2 of 9).

### 4.2 Bright layers beneath photographed ink and false marks

**Table 4. Layer intensity beneath marks on PHerc. 500P2.**

| PHerc. 500P2 | Places / squares | Layer, grey levels (95%) | Stand out |
|---|---|---|---|
| Ink-map marks on photographed ink | 26 / 18 | 3.1 (0.9 to 5.2) | 10 |
| **Ink-map marks on bare papyrus** | 14 / 10 | **3.9 (0.2 to 7.5)** | 5 |
| Photographed letters, placed by ink maps | 21 / 16 | 2.4 (0.8 to 4.0) | 6 |
| Photographed letters, placed by fibres | 27 / 20 | 0.0 (-1.4 to 1.4) | 4 |

The layer also lies under labelled writing of PHerc. 9B, 139 and 1667 (five sets, 2.0 to 7.6). False marks carry 125% of the value on ink (27 to 386%): not specific, by the rule. Of the 14 false marks, seven lie in one patch. Excluding that patch gives a mean of 3.1. On PHerc. 139, marks that only one of two maps shows carry 43% of the value under marks of both, "unclear" by that check's rule.

### 4.3 Other checks in the scan

**Table 5. Comparison of physical checks with false marks and chance.**

| Check | Known ink | False marks or chance | Verdict |
|---|---|---|---|
| Fading with depth, 841 and 814 | 191 of 261 pass (73%, 68 to 78)† | 35 of 51 pass (69%, 55 to 80)† | no use |
| Fading added to strength, 841 | rank value .850† | .843 without† | .02 was asked |
| A layer on top in the sharper scan, 814, 354 marks | .73 with it† | .72 without† | no use |
| Runs along the level fibres, 814 | .60 | .50 is chance | weak |
| Shows on the other face, 814 | .61, ink more often than false marks | .50 is chance | wrong way round for a warning |
| Plain brightness at 1.1 to 2.4 µm, 15 crops of 841, 814, 139 | median area under the curve .491 (.252 to .693) | 1 crop above all shifted labels, 1.1 expected | weak null: crops at most .93 mm wide, labels up to .2 mm off |

Weak cues do travel. Simple texture and structure measures, taught without the tested scroll, reached areas of .632 and .644 on PHerc. 139 and .558 and .598 on 1667, but called 20 to 65% of blank points ink. Looking at the raw scan works as exclusion: 43 of 188 withdrawn marks, on 13 scrolls, were cracks or gap edges†.

**Raw scans do hold something at ink-map marks.** In a count of 28 December, along strokes taken from another scan's map, raw layers at 2.4 µm are brighter than along the same strokes moved aside, by 3.2 standard deviations a mark on PHerc. 9B (36 marks), 3.2 on 139 (10), 1.3 on 841 (23) and .4 on 1667 (17, not significant). So the null in the last row may come from its small crops. Blind artificial intelligence (AI) readers named known letters of PHerc. 172 in raw views in 19 of 111 first answers (17%), above chance†. Neither count holds a mark known to be false, so neither tells ink from fibre.

**What does a quiet reading on the opposite face mean?** The directional reader experiment included 55 real fields. None had an independently signed face, so the reader learned the face labels on its training fields from V5 estimates. In the separate V5 depth check, 550 centres gave 3,393 fully measured observations including repeated windows. Of these, 1,069 paired a high inner score with a low outer score at .50. Both foci were within two voxels of their assigned endpoints in 674 cases. In 442 the two foci also lay more than two voxels apart. Reversing the assigned orders or reading both samples in the same order gave zero such separations. Requiring agreement with the local direction of CT brightness change left zero eligible observations. Thus a low score at one endpoint can depend on how the volume was sampled. Treating that endpoint as bare papyrus would give the reader its own answer key.

### 4.4 Detection thresholds estimated from the back of each sheet

At most 1.0% false ink on blank front papyrus and at most 1.0% on the back:

**Table 6. Recovery of known stroke length on PHerc. 841.**

| Share of known stroke length found | PHerc. 841, 3 sheets, 667 mm | PHerc. 814, 9 sheets, 8,086 mm | Fragments, 5, 811 mm |
|---|---|---|---|
| Reader V3 | 48.7 | 28.9 | 26.5 |
| Reader V5 | 47.0 | 30.3 | 59.8 |
| Mean of both, one cutoff | 49.4 | 33.5 | 49.1 |
| **Recipe, own back** | **59.5** | **38.3** | **33.7** |
| Recipe minus mean (95%) | +10.1 (6.8 to 12.7) | +4.9 (3.1 to 6.3) | -15.4 (-20.3 to -10.2) |
| Sheets where the recipe finds more | 2 of 3 | 6 of 9, one tie | 2 of 5 |

By the fixed rule the answer is "in part". Caps of 0.5 and 2% give +6.3 and +6.4 points on 841. **A cap is not equal error.** On 841 the single cutoff is stopped by the back (.95%) while only .11% of the blank front is marked. The recipe fills both caps (.96 and .95%). On 814 the front shares are .14 and .48%. So part of the gain is paid for with false ink in front.

The five sheets of 814 that did not choose the recipe give 37.4 against 31.0. On the third sheet of 841 the recipe loses (41.0 against 47.8); its back carries the most false ink.

**With one kind of false ink held equal,** at the recipe's frozen setting, against one cutoff on the mean:

**Table 7. Front and reverse detections under alternative thresholds.**

| | Recipe finds | its false ink, front / back | One cutoff, equal on the front only | One cutoff, equal on the back only |
|---|---|---|---|---|
| 841 | 64.1 | 1.4 / 1.5 | 66.3; -1.9 (-7.3 to 2.6) | 55.8; +8.7 (3.4 to 13.6) |
| 814, five sheets kept apart | 37.3 | 0.6 / 0.9 | 42.2; -7.8 (-9.6 to -6.1) | 32.8; +1.4 (-0.3 to 3.1) |
| Fragments | 72.1 | 7.5 / 0.9 | 77.6; -7.2 (-12.1 to -2.8) | 58.0; +11.6 (6.4 to 16.6) |

The last two columns give what one cutoff finds, then recipe minus cutoff (every millimetre weighs alike there, every sheet in the shares). So the back earns its place only when false ink on the back matters.

**What the back itself adds.** On PHerc. 841, scaling the mean log odds by each sheet’s back increased stroke recovery from 55.8% to 58.8% at matched back coverage. Filtering alone gave 56.0% and both steps together gave 59.1%. Growing accounted for the rest of the gain, with more marks on the nominally blank front.

**Table 7a. Change in stroke recovery from back scaling alone, in percentage points (95% percentile intervals).**

| Test set | Equal weight per sheet | Equal weight per unit of stroke length | Occupied squares |
|---|---|---|---|
| PHerc. 841, three sheets | +2.95 (−5.76 to 10.22) | +3.34 (−0.03 to 6.50) | 55 |
| PHerc. 814, five held-out sheets | +0.95 (−2.26 to 4.44) | −0.66 (−1.18 to −0.12) | 550 |
| Five photographed fragments | +7.28 (−4.02 to 16.74) | +6.28 (1.82 to 10.70) | 40 |

All three whole-sheet intervals include zero. The direction on PHerc. 814 changes with weighting. On the fragments the area marked on the nominally blank front rose from 1.69% to 3.34%, even though mean back coverage changed only from 0.856% to 0.864%. Thus the positive pooled result on fragments came with a larger front error. All 17 archived inputs, including four calibration sheets of PHerc. 814, reproduced the original group shares for both methods.

**Thresholding each back separately.** In an earlier count the mean cut at 1% of each sheet's back found 55.5 on 841 and 35.9 on 814, one cutoff 49.8 and 34.1, cluster enhancement [19] of the recipe's score 58.5 and 38.7. For this earlier unfiltered rule we recovered paired outcomes for three PHerc. 841 sheets and nine PHerc. 814 sheets. We resampled whole sheets within each roll with equal weight, holding its reported common cutoff fixed (0.60 and 0.58, respectively). Compared with that cutoff, thresholding at 1% of each sheet’s back increased mean stroke recovery by 5.69 percentage points on PHerc. 841 (95% percentile interval −5.00 to 14.59, all 27 ordered resamples) and 1.80 on PHerc. 814 (−2.93 to 5.91, 20,000 resamples). For PHerc. 841, choosing the archived common cutoff nearest to 1% instead gave 0.59 and a gain of 4.40 points. These conditional intervals concern the earlier threshold rule only.

**How well does a common cutoff transfer?** For each sheet in the earlier comparison, we chose the cutoff giving mean back coverage closest to 1% on the other sheets of the same scroll. We then applied it to the omitted sheet. On PHerc. 841, calibrating from each sheet’s own back recovered 55.46% of strokes on average, compared with 51.70% for the transferred cutoff. Two of three sheets improved. Mean back coverage was 0.98% and 1.88%, respectively. On PHerc. 814 the corresponding recovery rates were 35.88% and 34.40%, with gains on six of nine sheets and back coverage of 0.99% and 1.03%. Calibration transferred unevenly, particularly on PHerc. 841. This comparison measures performance under a common calibration procedure without ensuring equal realized false-ink rates.

**The gain is a redistribution.** There the 8 of 12 sheets whose back held less than 1% under a common cutoff gained, and the other four lost. One sheet of 814 fell from 38.8 to 25.1%, though its blank front held only .10% false ink.

**Why one number can't serve.** The cutoff that leaves 1% of the back runs from .39 to .71 over 25 scrolls, and is .81 on PHerc. 172. Its spread between scrolls is .087, between sheets of one scroll .082†.

**Thin strokes stay lost.** On 841 29% of strokes about .3 mm wide show and 98% at .8 mm†; on 814 29% and 88% (.7 mm)†. The key draws weak strokes thinner, so "thin" partly means weak. On photographed ink the link is weaker: 19% under .35 mm, 33% above .5 mm for Reader V3†.

### 4.5 Estimating false fractions by mark strength

**Table 8. Confirmation of front marks on PHerc. 841 by estimated strength.**

| PHerc. 841, reconstructed count | Marks | Less than half confirmed by the sharper scan's map |
|---|---|---|
| Ink likely | 83 | 3 of 83, 4% (1 to 10) |
| Can't tell | 46 | 19 of 46, 41% (28 to 56) |
| No better than the back's marks | 33 | 14 of 33, 42% (27 to 59) |

We reconstructed the 162 front and 54 back marks on the three PHerc. 841 surfaces from the original V3 and V5 maps. We used eight-connected components at a mean map intensity of at least 128 on the 0–255 scale, with the original 0.35 mm² minimum area. We registered each published sharp map to the reader grid by area averaging. Reducing it first in 8 × 8 pixel blocks and then averaging to the reader grid gave the same three counts as direct area averaging. Table 8 shows Wilson intervals.

The strength score ranked 126 front marks with at least half their area confirmed above 45 comparison marks with an area under the receiver operating characteristic curve of 0.843 (0.70 required). The comparison group included front and back marks with at most one tenth of their area confirmed. The back-based curve estimated that 34.2% of the 162 front marks were false. The sharp map left 36 of 162 (22.2%) less than half confirmed. These are different outcomes. In particular, the sharp model itself accepted 43% of strong back marks at the half-area criterion in a separate test. The 3 of 83 figure measures failure to match the model.

On PHerc. 814, where the score was set, the area under the curve was 0.75, and 1 of 70 “ink likely” marks was less than half confirmed.

The lowest word does not mean fibre: more than half of those marks are confirmed. Over 25 scrolls 716 front marks and 50 back marks get the word; 15 scrolls get none in front. The curve is fitted to the same marks, so half against half is fairer: 222 in front, 29 on backs (.13)†.

## 5. Negative results and sources of error

- **Flakes in front of the sheet.** They kept to known ink on three sheets of 841 (.57, .60, .67) better than to false marks (.45 to .49)†. On PHerc. 1203 the sign did not return on a second tracing†.
- **Local cutoffs.** At equal false ink in front, about 30 rules by sheet, mark and gap gained at most 0.9 points on 814 (2 asked), a small corrector network 2.3 (3 asked)†. Scaling each place by its surroundings, as local document thresholds do [20], found 13% where one cutoff found 33%†.
- **Enlarging the scan** 1.25 or 1.5 times: at best -1.0 (814) and +1.0 (841) points, 3 asked. Averaging eight turned views: -6.2 and +2.2.
- **Two readers for one.** The mean adds 0.7 points (-1.2 to 2.2) to the better reader on 841 and loses 10.6 (7.1 to 13.1) on the fragments.
- **Our first statement about the recipe.** It passed its rule on 24 December with the back held equal. A count with the front held equal turned it round that day.

## 6. Limitations

1. **The key on rolls is a model** (section 2). Strokes that both the readers and the key draw wrongly count as found for every method, and they may share a teacher.
2. **One test roll with three sheets.** We chose the recipe on PHerc. 814 and tested it on PHerc. 841. Earlier experiments had already used PHerc. 841, and V5’s training exposure remains uncertain. Under the joint error cap, recovery improved on PHerc. 841 but fell on the photographed fragments. On those fragments the front reached its error limit while the backs stayed nearly blank. The recipe recovered no ink on one of the five fragments.
3. **Cutoffs were read off the test sheets**, for every method alike.
4. **Uncertainty about the negative control.** Text on the back of one Herculaneum roll is published [21]. On PHerc. 172 half or more of the back's ink lies on front ink (.50 to .65, .27 to .41 by luck)†, and a line drawn from it hides writing at 14 of 16 places†. A decoy must also look and count like the false case it stands for [13]; we have not shown that back marks do. A direct check needs independently identified faces and blank places on the same physical layer near known ink. The endpoint test in 4.3 supplied neither.
5. **Transfer from opened to closed material.** The roughness null rests on 500P2, which was open, cleaned and handled, unlike a closed roll. The two models that placed its letters may have learned it.
6. **Reconstruction of the PHerc. 841 table.** The original per-mark file remains unavailable. Our reconstruction reproduced every reported category count, but a matching total cannot establish that every individual mark had the same overlap.
7. **Nearby marks** are not independent.
8. **Embargoed calibration scroll.** Its publication notice bars formal analyses without organizer permission until 25 June 2027. The omitted internal subsection, the roughness sign calibration, and part of the strength-score weights depend on it.

## 7. Discussion

Our roughness null agrees with optical height maps, where no general roughness cue was found [5]. We add CT and a sensitivity. The bright layer resembles a sign seen on PHerc. 139 [6]; false marks share it. We differ in part from the finding that depth profiles carry over [7]: those were CT profiles on fragments, ours a reader's scores on rolls. Training-free texture has found ink in PHerc. 172 [22], without a transfer test.

In the published blank test three readers mark 26.9% [6], 10.4% [9] and 5.4% [10] of one segment. Our cutoff and chance per mark are a decoy search [13] and a rank among reference marks [14], neither of them ours. The warning that a quiet back is no proof of a better reader [11] fits our fragments.

Evaluations should report false-positive area on the front and back separately, the results under a joint error cap, and the acceptance rate of the reference model on presumed blank backs.

A later PHerc. 800 field test illustrates the role of control placement. Among 94,662 pixels near dark CT features and 11,077 distant pixels, the near-to-distant ratio of displayed mark fractions was 3.37 on the proposed face and 0.72 on its reverse. Local matching weakened the contrast. Neither of the two candidate windows had a distant control. The observation cannot identify ink or a crack at either site.

## 8. Conclusions

Neither the expected increase in roughness nor the thin bright layer distinguished photographed ink from background on PHerc. 500P2. Normalizing to the back of each sheet increased recovered stroke length on PHerc. 841 under a joint front-and-back error cap. Matching front error alone removed the gain, and the joint-cap result did not transfer to photographed fragments. A second photographed front, registered using fibres and evaluated against nearby verified blanks, would test whether the physical null extends beyond the single opened specimen.

## 9. Contributions and acknowledgements

AI agents under the direction of the project lead designed, ran and checked everything. The first assistant account did the raw-scan tests, the recipe, the score, the depth work and the two-error test (22 to 27 December 2026). Other groups ran the brightness, texture and blind raw-scan tests. No papyrologist took part.

Scans, surfaces and sharp-scan maps: Vesuvius Challenge and partners (**CC BY-NC 4.0**) [23]. Reader V3 (MIT) [16] and Reader V5 (weights **CC BY-NC 4.0**) [17]: Domenico Russo. Tracings of the photographed ink: the Hugging Face set `vincentl065/herculaneum-ink-labels` (**CC BY-NC 4.0**). The public ink maps of `PHerc. 500P2` placed its letters and gave the marks of 4.2. Mandatory dataset citation: **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [23].

## 10. Data and code availability

**Public code, models, datasets, and companion preprints:**
- Review protocol, negative-control workflow, and physical-check helpers: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Companion Paper 06 on label-free recto/verso orientation from CT fibres and air gaps: [06-identifying-written-face-from-ct-fibres-and-gaps.md](06-identifying-written-face-from-ct-fibres-and-gaps.md).
- Companion Paper 04 on photographed-fragment transfer: [04-simulated-stroke-and-photo-supervision-transfer.md](04-simulated-stroke-and-photo-supervision-transfer.md).
- Public changelog and preprint archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Challenge CT volumes (including `PHerc. 500P2` `20250526151718`): [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**), and upstream readers `domenicor046/reader-v3` [16] and `domenicor046/reader-v5` [17] on Hugging Face.

**Limitations on redistributed artifacts:** Intermediate per-mark tables, local follow-up scripts, directional-endpoint JSON logs, and internal review records are retained offline rather than redistributed here. Reader V5 maps carry **CC BY-NC 4.0** terms; `PHerc. 500P2` photographs and labels are governed by their upstream host's redistribution terms; and mark tables referencing protected scroll coordinates remain offline. One embargoed-scroll subsection from the internal manuscript (former Section 4.6) is omitted pending organizer publication clearance through 25 June 2027.

**Data attribution & license:** Scroll-derived data, statistics, and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [23].

## References

1. Clifford Seth Parker, Stephen Parsons, Jack Bandy, Christy Chapman, Frederik Coppens, William Brent Seales. 2019. From invisibility to readability: Recovering the ink of Herculaneum. PLOS ONE 14(5). https://doi.org/10.1371/journal.pone.0215775
2. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (preprint). https://arxiv.org/abs/2606.29085
3. Vesuvius Challenge. 2025. Master Plan. scrollprize.org, 25 July 2025 (archived page). https://scrollprize.org/master_plan
4. Vito Mocella, Emmanuel Brun, Claudio Ferrero, Daniel Delattre. 2015. Revealing letters in rolled Herculaneum papyri by X-ray phase-contrast imaging. Nature Communications 6, 5895. https://doi.org/10.1038/ncomms6895
5. Giorgio Angelotti, Federica Nicolardi, Paul Henderson, W. Brent Seales. 2026. Ink detection from surface topography of the Herculaneum papyri. Scientific Reports 16, 27835. https://doi.org/10.1038/s41598-026-58467-1
6. Erwin Nieuwlaar. 2026. ink9um-dense-native: Native ink detection, measured and hardened. Software and self-reported results, GitHub and Hugging Face, not peer reviewed. https://github.com/Nieuwlaar/ink9um-dense-native
7. lmgisme. 2026. vesuvius-depth-features: Cross-Fragment Ink Signal Generalization in Herculaneum Scroll CT Data. Software and self-reported results, GitHub, not peer reviewed. https://github.com/lmgisme/vesuvius-depth-features
8. cabbry. 2026. First Letters field notes. Self-reported results, GitHub, not peer reviewed. https://github.com/cabbry/first-letters-field-notes
9. Domenico Russo. 2026. Reader v2: beats every public 9 um ink model on the 116 keV First Letters scan protocol. Model and self-reported results, GitHub and Hugging Face, not peer reviewed. https://github.com/DomRusso2/reader-v2
10. inksweep (VikramLex). 2026. inkbench: A benchmark of the public 9 um ink-detection readers for the Herculaneum scrolls. Software and self-reported results, GitHub, not peer reviewed. https://github.com/inksweep/inkbench
11. Ammar-S-Malik. 2026. QuietInk: Does training an ink model on the blank backs of papyrus make it mark less false ink? Software and self-reported results, GitHub, not peer reviewed. https://github.com/Ammar-S-Malik/QuietInk
12. colinrobinson-labs (Colin Robinson). 2026. ink-placebo-check. Software and self-reported results, GitHub, not peer reviewed. https://github.com/colinrobinson-labs/ink-placebo-check
13. Joshua E. Elias, Steven P. Gygi. 2010. Target-Decoy Search Strategy for Mass Spectrometry-Based Proteomics. Methods in Molecular Biology 604, 55-71. https://doi.org/10.1007/978-1-60761-444-9_5
14. Stephen Bates, Emmanuel Candès, Lihua Lei, Yaniv Romano, Matteo Sesia. 2023. Testing for outliers with conformal p-values. Annals of Statistics 51(1), 149-178. https://doi.org/10.1214/22-AOS2244
15. Bradley Efron. 2004. Large-Scale Simultaneous Hypothesis Testing: The Choice of a Null Hypothesis. Journal of the American Statistical Association 99, 96-104. https://econpapers.repec.org/RePEc:bes:jnlasa:v:99:y:2004:p:96-104
16. Domenico Russo. 2026. Reader V3: clearer letters on scrolls it has never seen (model and code). Software, GitHub, MIT. https://github.com/DomRusso2/reader-v3
17. Domenico Russo. 2026. Reader V5: whole rows of letters on sheets it was never trained on (model and code). Software, GitHub and Hugging Face, weights CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
18. Domenico Russo. 2026. reader-v2-labels. Ink labels cut from machine-drawn ink maps, Hugging Face, MIT, not peer reviewed. https://huggingface.co/datasets/domenicor046/reader-v2-labels
19. Stephen M. Smith, Thomas E. Nichols. 2009. Threshold-free cluster enhancement: addressing problems of smoothing, threshold dependence and localisation in cluster inference. NeuroImage 44(1), 83-98. https://doi.org/10.1016/j.neuroimage.2008.03.061
20. Jaakko J. Sauvola, Matti Pietikäinen. 2000. Adaptive document image binarization. Pattern Recognition 33, 225-236. https://doi.org/10.1016/S0031-3203(99)00055-2
21. A. Tournié, K. Fleischer, I. Bukreeva, F. Palermo, M. Perino, A. Cedola et al. 2019. Ancient Greek text concealed on the back of unrolled papyrus revealed through shortwave-infrared hyperspectral imaging. Science Advances 5(10), eaav8936. https://doi.org/10.1126/sciadv.aav8936
22. Oleksandr Korotetskyi, Michal Haindl. 2026. Volumetric Texture Analysis for Unsupervised Ink Detection in Herculaneum Papyri. CAA2026 proceedings community, Zenodo. https://doi.org/10.5281/zenodo.20766169
23. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales. 2023. EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
