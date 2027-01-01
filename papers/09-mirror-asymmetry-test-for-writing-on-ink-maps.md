# A mirror-asymmetry test for writing on ink maps of Herculaneum papyri

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/09-mirror-asymmetry-test-for-writing-on-ink-maps.tex) · [PDF](pdf/09-mirror-asymmetry-test-for-writing-on-ink-maps.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the mirror-asymmetry analysis on sharp and coarse ink maps, the orientation-separated recount of `1,237` eligible coarse maps (descriptive only because upright writing direction is unverified), the comparison with Greek LineNet, the synthetic random-stroke controls, and the `PHerc. 841` upright/rotated reader breakdown. Several follow-up checks remain incomplete: the full `PHerc. 139` `w053` sharp-map assay covered `57.42 cm²` of supported mesh area (below the planned `100 cm²` exposure) with unverified blank status (`Partial`); matched sharp opposite-face back maps of `PHerc. 814`, `139`, and `172` were unavailable (`Blocked`); and no new three-scroll sample with an edition and whole columns as independent units was verified (`Blocked`). One embargoed-scroll subsection from the internal manuscript (former Section 4.7) has been omitted pending organizer publication clearance through 25 June 2027.

## Abstract

A mirror reflection preserves the local structure of an ink map while reversing the handedness of asymmetric letters. We tested whether a Greek letter classifier could use this difference to detect writing without a transcription. We compared the counts of nine asymmetric capitals on 115 published maps with visible writing from five Herculaneum scrolls, using a letter reader trained without the scroll being tested. Merging possible overlaps yielded 104 analysis units. The classifier made 330 calls to asymmetric capital classes on the original maps and 104 on the reflected maps (original-map share 0.76, 95% interval 0.72–0.80). Four of five scrolls showed a significant excess individually. Thirteen symmetric capitals gave counts of 354 and 371. Iota, excluded in advance, also favoured the original maps, chiefly on one scroll. Both the ink model and the letter classifier affected the result. On 1,237 additional coarse maps with uncertain orientation, reflections yielded more calls in both orientations. On the full PHerc. 139 benchmark chart, the reader made two asymmetric calls on the original and none on the reflection. Blank status was unverified. At 0.90 confidence, eight random-stroke fields yielded no asymmetric calls. On two larger synthetic pages with rows of strokes, one asymmetric call occurred on a reflection. Mirror asymmetry can support a map-level inference on surfaces with legible writing. Its empirical false-alarm rate on sharp maps of unwritten material remains unknown.

**Keywords** · mirror asymmetry, ink detection, false positives, papyrus, negative controls

## 1. Introduction

Networks that detect ink in X-ray computed tomography (CT) [1] have enabled editions of text inside closed scrolls [18]. Their maps also contain false marks, and expectation can influence the recognition of letters or other forms in noise [2, 3, 4]. Current prize rules require controls against false positives without prescribing a numerical test [5].

Mirror reflection preserves the spatial arrangement of ink scores while reversing the handedness of letterforms. An internal control is possible if nontextual marks are equally likely to occur in either orientation. Mocella and colleagues used asymmetric letters such as Β and Κ to orient a reading in 2015 [6]. Related approaches include the study of visual chirality [7] and the use of reversed decoys in protein identification [8, 9].

The closest work is Hendrick's public Scroll Text Reader. It counts all capitals on a map and on its mirror image (120 against 96 on one map of PHerc. 1667) and calls the result weak, because many Greek capitals are symmetric [10]. We count only the capitals that change, state a chance for each scroll, and look for where the test fails.

## 2. Data

**Sharp maps.** Published ink maps of published surfaces, from the Vesuvius Challenge open data. Writing is visible on them by eye. None is scored here against an edition, so "known writing" means visible writing. The scans have voxels of 2.399 µm (PHerc. 139 and 814), 2.401 µm (9B), 2.215 µm (500P2, 111 keV) and 7.91 µm (172, 53 keV). One published ink model drew the maps of 9B, 500P2 and 814. The job files do not name the model for 139 and 172. We do not know which scrolls taught these models.

**Coarse maps.** Scans of 8.64 µm (9B), 9.362 µm (814) and 9.366 µm (841), drawn by public models: ink_9um [11], Reader V3 [12], Argus V3 [13], Reader V4 and Reader V5 [14]. V3, V4 and Argus were taught on parts of 9B and 814. PHerc. 841 is new to them by the records. For V5 we have only its author's word, and one of its named sources holds pieces of 841.

**Letter reader.** Reader A, a network with 4.8 million parameters, names a 5.8 mm window as one of 24 capitals or no letter. It was taught on published columns of an embargoed rolled scroll (identifier omitted pending organizer publication clearance through 25 June 2027), letters recovered there by earlier readers, photographed papyri [15] and letters graded by artificial intelligence (AI) of other scrolls. No mirrored letter was among the lessons. Four versions each leave out whole scrolls (172; 139; 9B and 500P2; 814 and 841), and we always used the one that had not seen the scroll. At known places on sharp maps of 500P2 it names 22 of 28 letters read from a photograph or traced by annotators, against 13 of 224 at shifted places.

**Tuning.** The letters and the sure limit (.90) were fixed after sharp maps of 9B, 500P2, 841 (3 maps) and 343P (8 maps) had been counted. PHerc. 814, 139 and 172 are the confirming scrolls. The limit for coarse maps (.50) was chosen on V3's maps of 9B and 814 and checked on 841.

## 3. Methods

**Reading.** The contrast of each map is stretched between its own 35th and 99th percentile. The reader looks every 0.5 to 0.7 mm at three letter sizes (0.9, 1.1 and 1.35 of 2.8 mm) and gives each place its best letter and a certainty. The mirror image is read the same way.

**Letter classes.** We use *one-way* for capitals that change under mirror reflection and *two-way* for capitals classified as reflection-symmetric. The one-way letters are Β, Γ, Ε, Ζ, Κ, Ν, Ξ, Ρ and lunate Σ. Two-way letters are Α, Δ, Η, Θ, Λ, Μ, Π, Τ, Υ, Φ, Χ, Ψ and Ω. Iota and Omicron were left out before the test and are reported apart.

**Counting rule.** We pooled the three letter sizes on a common scale, retained the highest-confidence mark irrespective of its assigned letter, and suppressed other marks within 2.7 mm. Tables 1 to 4 report this one-mark-per-location count. Alternative counts applied to the same detections are shown below.

**Table A. Counts on original and mirrored maps under four rules for combining detections.**

| Rule, five scrolls at .90 | One-way | Two-way |
|---|---|---|
| **One per place, all letters compete (used here)** | **330 / 104** | **354 / 371** |
| One per place, only letters of the counted class compete | 347 / 108 | 368 / 376 |
| Three sizes apart, as the program first ran | 459 / 125 | 507 / 531 |
| Sizes joined without one scale, a slip in an earlier recount | 430 / 116 | 479 / 517 |

The one-way share is .76 to .79 under all four. The written rule asks for one count per place over all three sizes, which fits the first two. With sizes apart, one letter can count three times. "As first run" marks these below. Table 5 and sections 4.6 and 5 use them too, unless marked.

**Randomization test.** Under the null hypothesis, the original map and its mirror are exchangeable. We swapped the two counts within whole analysis units in 100,000 random draws for a one-sided test, retaining a positive lower bound for the permutation probability [16]. We resampled whole units for the reported intervals.

**Units.** Two published surfaces can show the same papyrus, as others have reported for PHerc. 139 [17]. We searched all pairs of maps of a scroll for one shift at which equal letters coincide. Two pairs are plainly the same papyrus: one of 9B (24 of 41 letters coincide, 1.3 expected) and one of 139 (26 of 88, 2.1 expected). Nine more were doubtful by a cutoff taken from pairs of different scrolls. We merged all eleven, which turns 115 maps into 104 units.

**Exchangeability assumption.** For any fixed reader, false marks are equally frequent on a map and its mirror image if a noise pattern and its mirror image are equally likely. The assumption concerns the distribution of background patterns on the map. A classifier with orientation-dependent responses can still be used if these patterns satisfy reflection symmetry. Slanted fibres, image processing or an ink model with a learned handedness would break this.

**Decision thresholds and timing.** The rule file says it was written on 24 December 2026, 00:07 UTC, before the confirming maps were read: pass at chance .05 or less on two of 814, 139 and 172. It entered version control only on 25 December, 06:52 UTC, so the time is the file's own word. The .50 limit is dated 01:33 (rule), 02:01 (choice) and 02:05 UTC (check). The count on one scale, the merged units, the split by letter and the two-way count of all five scrolls were made on 27 and 28 December, after the results were known.

**Later visual check.** A separate PHerc. 172 review showed each blind reader the entire permitted chart and then overlapping sections at full resolution. Fronts, reverse views, available depths and their valid support had matching bounds. Reviewers locked their first judgments before seeing earlier proposals and counted shared papyrus once. This procedure kept the location and orientation of a mark in view and recorded where a comparison was missing. It did not change the mirror test or its cutoffs.

## 4. Results

### 4.1 Sharp maps

**Table 1. Marks at certainty .90 or more, map / mirror image. The unit is a map or a merged group of maps.**

| Scroll | Maps (units), cm² | One-way, one per place | Share (95% range) | Units ahead / behind | Chance | One-way as first run (sizes apart) | Two-way, one per place |
|---|---|---|---|---|---|---|---|
| 814, confirming | 12 (8), 438 | 29 / 8 | .78 (.70 to 1.00) | 7 / 0 | .008 | 35 / 10 | 40 / 34 |
| 139, confirming | 22 (21), 949 | 61 / 14 | .81 (.71 to .90) | 13 / 3 | .0005 | 84 / 18 | 77 / 76 |
| 172, confirming | 17 (14), 1,437 | 192 / 66 | .74 (.69 to .79) | 14 / 0 | .0001 | 263 / 75 | 176 / 196 |
| 9B, seen before | 18 (16), 324 | 31 / 10 | .76 (.60 to 1.00) | 6 / 0 | .016 | 51 / 14 | 31 / 25 |
| 500P2, seen before | 46 (45), 256 | 17 / 6 | .74 (.44 to .91) | 8 / 3 | .098 | 26 / 8 | 30 / 40 |
| Three confirming | 51 (43), 2,824 | 282 / 88 | .76 (.72 to .80) | 34 / 3 | .00001 | 382 / 103 | 293 / 306 |
| **All five** | 115 (104), 3,405 | **330 / 104** | **.76 (.72 to .80)** | 48 / 6 | .00001 | 459 / 125 | 354 / 371 |

Table 1 was recounted from the stored marks. A dagger † marks a figure that rests on a written report only.

All three confirming scrolls pass. The sharp maps of 841 and 343P, also seen before, hold too few marks to test (5 / 0 and 2 / 1) and are not in the sums. The first run on all 38 maps of PHerc. 139 gave 125 to 25, and on all 53 maps of 172 906 to 396†. We could recount only the 22 and 17 maps whose marks were kept.

If background marks are equally frequent in both orientations, the 104 mirrored detections estimate false detections among the 330 original-map calls, about one third (25% to 39%). This estimate concerns the map as a whole. It does not assign an identity to an individual mark.

**Table 2. The five scrolls by letter, one per place, .90. No Beta or Xi reached it.**

| | Ν | Ε | Σ | Ρ | Κ | Γ | Ζ |
|---|---|---|---|---|---|---|---|
| Map | 138 | 56 | 74 | 35 | 16 | 10 | 1 |
| Mirror image | 23 | 28 | 37 | 7 | 4 | 5 | 0 |

Nu carries half of the lead. Without it the others lead 192 to 81 (share .70, .65 to .76).

**Table 3. The same maps at other limits, one per place; ranges from redrawing maps.**

| Certainty at least | One-way | Share (95% range) | Two-way | Share (95% range) |
|---|---|---|---|---|
| .50 | 4,341 / 3,748 | .54 (.53 to .55) | 3,938 / 4,257 | .48 (.47 to .49) |
| .70 | 1,999 / 1,462 | .58 (.56 to .60) | 1,976 / 2,123 | .48 (.47 to .49) |
| .90 | 330 / 104 | .76 (.72 to .80) | 354 / 371 | .49 (.47 to .51) |
| .95 | 93 / 13 | .88 (.82 to .93) | 111 / 122 | .48 (.43 to .52) |

### 4.2 Symmetric capitals as an internal control

The near balance of the two-way letters argues against an orientation effect common to all letter classes. Individual classes nevertheless show measurable departures from balance.

They lean slightly to the mirror, clearly so at the lower limits. One cause is visible. Where the map reads Ν (138 places), the mirror image reads Η at 29, at a certainty of .40 or more. Where it reads Σ (74), the mirror image reads Ο at about 30. Mirrored one-way letters feed the other classes.

Iota looks the same mirrored and still leads, 717 to 610 (share .54, .52 to .56, chance .0002). Most of it is PHerc. 172 (584 to 492); the other four together give 133 to 118. Omicron gives 61 to 81. With both included, the 15 symmetric capitals lead 1,132 to 1,062 (.52, chance .02). At .50 Iota and Omicron together are even (10,973 to 10,940). We cannot explain the lead at .90. The one-way share on 172 (.74) lies far above .54, but a lead of a few points is no proof of writing.

### 4.3 Coarse maps: the test follows the ink model

**Table 4. Limit .50, one per place. PHerc. 9B and 814 together: 30 maps, 24 units.**

| Ink model | One-way | Share (95% range) | Chance | Two-way |
|---|---|---|---|---|
| Sharp maps, same surfaces | 979 / 802 | .55 (.53 to .58) | .003 | 970 / 1,030 |
| Reader V4 | 1,201 / 966 | .55 (.53 to .57) | .0007 | 1,340 / 1,399 |
| Reader V3 (chose the limit) | 1,025 / 856 | .55 (.51 to .57) | .016 | 1,311 / 1,315 |
| Argus V3 | 883 / 767 | .54 (.51 to .55) | .007 | 1,161 / 1,139 |
| ink_9um (9B only, 18 maps, 16 units) | 559 / 561 | .50 (.46 to .54) | .53 | 512 / 493 |

Writing is there in every row. The older model's maps lose letters: on our run of it, Reader A names 4 of 26 known letters of 500P2†. But its row covers 9B only. On 9B alone all leads are small: V4 453 to 386 (chance .03), sharp maps 339 to 283 (.06), V3 378 to 331 (.12), Argus 304 to 270 (.14). Their ranges overlap that of ink_9um. The clear difference between ink models is on PHerc. 841.

That scroll (three surfaces) is new to the letter reader. As first run, V5's maps give 79 to 18, the sharp maps 100 to 43 and ink_9um 173 to 178. With one mark per place these are 38 to 15, 46 to 31 and 90 to 84, with chances of .0009, .012 and .30 for squares of 2 cm. Squares are not independent, and with three surfaces as units no chance under .125 is possible. As first run, Argus V3 gave 100 to 56, V3 99 to 59 and V4 85 to 57 (stored totals; the marks are not kept).

### 4.4 The test also follows the letter reader

**Table 5. Historical comparison of asymmetric calls on V5 maps.** The three sizes were counted separately. The cutoff was 0.50 except for B, which used 0.492 on PHerc. 841 and 0.565 on PHerc. 814. The score is the difference in counts divided by the square root of their sum. PHerc. 814 contributed 30 maps covering both faces.

| Letter reader | PHerc. 841 (score) | PHerc. 814 (score) | Known letters named, of 141 |
|---|---|---|---|
| A, in use | 79 / 18 (6.2), upright only | 502 / 413 (2.9) | 66 |
| B, taught on V5's maps of one scroll | 222 / 171 (2.6) | 394 / 405 (-0.4) | not scored |
| C, B plus real false marks and mirrored letters as "no letter" | 103 / 69 (2.6) | 169 / 109 (3.6) | 58 |
| D, C with a view of the whole line | not read | 179 / 142 (2.1) | 39 |
| E, A taught on with marks from nominally blank papyrus | not read | 30 / 17 (1.9) | 58 |

The results on PHerc. 814 informed reader selection. The final column reports the original naming experiment.

**Orientation on PHerc. 841.** Table 5 gives the historical comparison. Reader A used upright maps, whereas the reported totals for B and C combine upright and 180° views. We repeated the count separately for each view on the same three maps, retaining the separate sizes and the 30-pixel exclusion radius within each size. At its original cutoff of 0.492, B gave 119 original and 71 mirrored calls upright (score 3.48), and 103 and 100 after rotation (0.21). The two views exactly reproduced the published total. At the common cutoff of 0.50 the upright counts for B were 113 and 69 (3.26), compared with A’s 79 and 18 (6.19). Pooling orientations therefore accounts for part of the difference between A and B.

We reapplied C’s original pair of networks on the same three surfaces. The combined counts reproduced the historical results at all four checked cutoffs from 0.50 to 0.80. At 0.50 the original and reflected counts were 61 and 27 (score 3.62) upright and 42 and 42 (score 0.00) after rotation. The upright score remained below A’s at the same numerical cutoff. These scores compare readers on repeatedly used images. The cutoff need not imply the same false-alarm rate for each reader.

All readers used the same orientations on PHerc. 814. Reader B made 11 more mirrored than original calls. C had a higher standardized score than A, although A had more excess calls (89 versus 60). Both reader and endpoint should be fixed before testing a new map.

### 4.5 Estimated power by mapped area

We redrew maps of each scroll from Table 1. Twelve maps gave a power of 91% on PHerc. 814 (440 cm²), 81% on 139 (520 cm²) and 72% on 9B (220 cm²). On 172 five large maps sufficed (420 cm²). On 500P2 45 maps (250 cm²) gave 48%. This takes maps as independent and assumes writing as clear as here. With fewer than five informative maps no chance under .05 is possible.

### 4.6 Tests on presumed blank surfaces

V5's maps of 934 of our own small cuts (19 scrolls, 1,964 cm²) include the outward face, which in a roll normally bears no writing. There the counts are level: 4,551 to 4,649 upright and 4,601 to 4,570 turned by 180 degrees†. But the written faces are level too, also where writing is known. This shows no false alarm on such maps, and nothing about power.

We located the PHerc. 139 blank benchmark cited in [24] and checked its nominal footprint. Its registered 362 × 504 coordinate grid represents a full rectangular canvas of 66.9 cm² on the coarse scan, before exclusion of unsupported cells. The matched 2.399 µm mesh contained 2,515,696 valid vertices. Summing the three-dimensional areas of 5,023,858 supported triangles yielded 57.42 cm², leaving at least 42.58 cm² to reach the planned control exposure. This calculation measures chart geometry. It does not establish that every supported location is bare. The earlier reference-mark archive omits this chart. We therefore took the geometric centre of its canonical sharp TIFF, reduced by averaging 16 × 16 pixels at a time as in the original assay. The two networks in the held-out PHerc. 139 fold scored a 5 × 5 mm square inside a 9.83 mm square crop selected before scoring. Among 213 eligible centres per orientation across three scales, no capital reached 0.90 on the original or the reflection. These overlapping windows represent one 0.25 cm² field. Normalization used the enclosing crop. A second analysis normalized the full chart and verified that its reduced centre pixels matched the pilot input.

On the full chart, Reader A evaluated 50,630 centres on the original and 50,608 on the reflection. The three search scales produced 27 and 18 scores of at least 0.90, respectively. After suppression of nearby calls across scales, seven capitals remained on the original and five on the reflection. Two of the seven original calls and none of the five reflected calls were asymmetric. The reader mask covered a nominal 57.78 cm² in the image plane. Its intensity criterion and planar pixel areas differ from the mesh calculation. The views sample the same chart, and no independent check established that the locations were blank. The two calls therefore cannot be classified as false alarms.

**Comparison with a public line reader.** We applied Hendrick’s Greek LineNet [10] with the released `letters-v2-ccby` weights to the same three V5 maps of PHerc. 841 and the same sharp PHerc. 139 benchmark chart. We fixed letter height at 2.8 mm, left language modelling off and used the same numerical cutoffs as Reader A. We counted retained glyphs from each upright view and its horizontal reflection. LineNet locates lines and decodes sequences, while Reader A scores windows and suppresses nearby calls. Their confidence scales and numbers of opportunities differ.

On PHerc. 841 at 0.50, LineNet returned 12 capital calls on the original maps and 29 on their reflections, including one and six asymmetric capitals, respectively. Reader A returned 114 and 96 calls, including 38 and 15 asymmetric capitals. LineNet gave fewer asymmetric calls on the original in all three pairs. On PHerc. 139 at 0.90, LineNet made four calls on the original and three on the reflection, with no asymmetric calls. The excess seen with Reader A on PHerc. 841 therefore failed to transfer to this reader at a common numerical threshold. The small sample and different calibration preclude an accuracy ranking.

We also applied Reader A’s two fold-zero networks to eight independent, seeded 7.2 mm square fields of random strokes. Each contained 22 straight segments with uniform orientation, random position and lengths of 0.5–2.4 mm. Each field and its exact horizontal reflection underwent the original contrast normalization, three-scale upright scan and one-mark-per-location suppression at 0.90 confidence. Across 4,688 windows the reader identified no asymmetric capital in either orientation. Five calls on the originals and two on the reflections belonged to other classes. With eight small fields and no asymmetric calls, the test has little power to detect a handed bias under this particular stroke distribution. Two additional 14.4 × 21.6 mm pages placed six randomly oriented strokes in each of sixteen groups arranged in four rows. Across 9,364 windows the original pages yielded no calls. One mirrored page yielded one asymmetric call, the other none. Grouped strokes can therefore receive a high-confidence asymmetric identity under this reader, although these two pages provide no reliable frequency estimate. Neither stimulus distribution reproduces the physical fibres or processing of a papyrus scan.

The later review completed all 113 approved full-resolution sections on 52 PHerc. 172 charts. One observed ordering of six places ranked first among all 720 permutations. The review searched 505 overlapping windows with at least three places, so that rank describes a selected window. The rear and displaced views help to test individual marks. None supplies a set of independently established blanks drawn with the sharp model. The 330 to 104 comparison in Table 1 still measures a lead on maps with visible writing.

## 5. Negative results and sources of error

**The null over 1,760 published maps is withdrawn.** We earlier read 1,616 to 1,634 one-way letters over 1,760 published maps of 16 scrolls as a balanced null. That total is not evidence:
1. It adds the upright and the turned reading. Β, Ε, Κ, Ξ and lunate Σ look the same flipped top to bottom, and a mirrored map turned by 180 degrees is that flip. Real letters of these five enter both sides and cancel.
2. The reader's contrast stretch turns faint speckle on a map without ink into marks.
3. The recovered roster contains no map labelled PHerc. 139. The reported failure on known writing there† cannot serve as a control for this collection.
4. The file names do not say which ink model drew them.

**Recount with separate orientations.** We fixed the rule before examining individual detections for this recount. The earlier pooled result was known. We excluded 523 maps of restricted or held-back specimens by filename before reading detections. For the remaining 1,237 coarse maps from ten scrolls we verified scale, sampling support and original–mirror pairing against the source maps. We applied a 0.50 cutoff and pooled sizes in physical coordinates, with the 2.7 mm exclusion radius and all classes competing. Equal scores retained their stored order. We could verify the stored rotation but could not establish the upright direction of the writing.

At the stored orientation, original and reflected maps yielded 8,278 and 8,593 asymmetric calls, respectively. At 180° the corresponding counts were 8,377 and 8,655. Reflections yielded more calls on seven of ten scrolls at the stored orientation and eight at 180°. Potential overlap between maps required us to treat each entire scroll as one group. A paired permutation test with one group per scroll cannot distinguish a within-scroll excess at conventional levels. The counts are descriptive. The different eligibility rules and pooling procedures also preclude a direct comparison with the earlier totals.

**Project-traced cuts.** On small cuts of PHerc. 841, 814 and 500P2 the smallest chance of four ways was .13, .59 and .48†. Six versions of the count were tried on these controls. One that corrects the flip and asks for ink under each mark showed 841's writing (.0016†) but missed 814 (.21†) and 500P2 (.026†; .0125 was asked), so by its rule it was dropped. On surfaces traced by others it gave a lead of 58 in 154 marks on 841 (.0048) and none on 814 (-1 of 180), where the report calls the letters plain by eye.

**Other sensitivity checks.** Asking two ink models for the same letter left 18 to 8 on 841 (one per place, .09). The last use on an unread scroll, 14 surfaces of PHerc. 1203 (44.5 cm²), gave a lead of 0 in 63 marks both ways up†.

**Effect of pooling orientations.** Another agent group dropped the mirror test after a small reader gave 289 to 281 on written faces and 92 to 98 on their backs†. Its program counted all 24 letters and pooled both turns. No lead is expected there even with writing.

The recount concerns coarse maps of unknown writing status. It cannot estimate the false-alarm rate on sharp maps of blank papyrus.

## 6. Limitations

- **Limited blank exposure on sharp maps.** One entire benchmark chart was scored. Its supported area falls below the planned 100 cm², and the presence of writing remains uncertain.
- **A symmetric letter leads too.** Iota gives 717 to 610, mostly on PHerc. 172, and we can't explain it. So a small lead is no evidence.
- **Handedness is not ink.** An ink model that draws strokes in a learned handedness would pass. Windows smaller than a letter are used against this [18], but slanted strokes remain possible, and the model behind the PHerc. 172 maps may have been taught on that scroll.
- **Scrolls it was not tuned on.** It held on sharp maps of 814, 139 and 172 and on published surfaces of 841. It failed on our own cuts of 841, 814 and 500P2.
- **Worn tests.** Several readers were judged on 841 and 814, and reuse weakens a test [19].
- **Few scrolls, one reader.** Maps of one scroll share scan, hand and ink model. Overlap was tested by letter positions only.
- **Late changes.** The merged units and the choice of counting rule came after the result. They lower the counts, not the conclusion.
- **Level text only.** Slanted lines are missed. Rows of random strokes fooled another letter reader [20]. Our eight isotropic fields and two row-structured pages cover only two synthetic backgrounds.
- **Embargoed training scroll.** Readers A to E learned from published letters or maps of an embargoed scroll whose formal-analysis subsection from the internal manuscript is omitted here pending organizer publication clearance through 25 June 2027.
- No papyrologist has checked any letter counted here.

A direct estimate of false alarms on sharp maps would require independently verified blank papyrus. The published PHerc. 139 material used for a separate ink-detection benchmark [24] offers one candidate for this control.

## 7. Discussion

The idea is the remark of Mocella and others [6], made into a count. We agree with Hendrick [10] that counting all capitals is weak: with our reader all 24 give 1,462 to 1,166, a share of .56 against .76 for the one-way letters.

Other label-free controls shuffle tiles [10, 21], reverse the depth [10] or audit ink models on patches [22]. A shuffled map breaks strokes as well as letters. The mirror keeps strokes, fibres and rows and tests handedness alone. One participant reports that Reader V3 scores mirrored and upright input alike [23], which is what the null needs from an ink model.

A later PHerc. 800 comparison found a higher fraction of displayed marks near dark CT features than farther away on the proposed face (ratio 3.37). The corresponding ratio on the opposite face was 0.72. Local matching weakened the association and neither small review window contained a distant control. These data identify a potential spatial confound in face comparisons. They cannot diagnose individual marks as cracks.

In a subsequent inspection of a curved feature on PHerc. 211, a damage-adapted reader gave its leading class a share of 0.826 after searching placements. It assigned the same class a share of 0.794 on the mirrored feature after a further search. The two values come from a selected case and from separately optimised positions. A matched reflection test would specify how the original position transforms before running the classifier.

## 8. Conclusions

A pooled excess of asymmetric capitals on original sharp maps persisted across several counting rules and three confirming scrolls. The imbalance of Iota and the dependence on reader and map quality limit interpretation of smaller effects. The decisive specificity test is a prespecified mirror comparison on at least 100 cm² of independently verified blank papyrus processed with the same sharp-map pipeline. Until then, the asymmetry provides a map-level indication of writing under the stated exchangeability assumption.

## 9. Contributions and acknowledgements

AI agents under the direction of the project lead did the work between 23 and 28 December 2026. One agent group wrote the rule, Reader A and the counts. A second taught the later readers. A third read the backs. The recount, the merged units and the split by letter were made for this manuscript. No papyrologist took part.

- Scans, surfaces and published ink maps: Vesuvius Challenge open data (**CC BY-NC 4.0**) [25]. `ink_9um`: Vesuvius Challenge, MIT [11].
- Reader V3 (MIT) [12] and Reader V5 (weights **CC BY-NC 4.0**) [14]: D. Russo. Argus V3 (MIT): ruiconte [13]. Reader V4: read from its published maps.
- Photographed letters: ICDAR 2023 set, **CC BY-NC 4.0** [15].
- Greek LineNet was developed by Chase Hendrick and contributors [10]. The released `letters-v2-ccby` weights use Hell-Char and synthetic glyphs and carry a CC BY 4.0 licence.
- Mandatory dataset citation: **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [25].

## 10. Data and code availability

**Public code, models, and datasets:**
- Review protocol, negative-control workflow, and mirror-test QA helpers: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Public changelog and preprint archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Underlying CT scans, surfaces, and published ink volumes: [Vesuvius Challenge Open Data](https://scrollprize.org/data) / [AWS Registry of Open Data](https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/) (**CC BY-NC 4.0**).
- Upstream public ink and letter models: [`scrollprize/ink_9um`](https://huggingface.co/scrollprize/ink_9um) [11], [`DomRusso2/reader-v3`](https://github.com/DomRusso2/reader-v3) [12], [`ruiconte/ink-swarm`](https://github.com/ruiconte/ink-swarm) [13], [`DomRusso2/reader-v5`](https://github.com/DomRusso2/reader-v5) [14], and [Scroll Text Reader / Greek LineNet](https://github.com/ChaseHendrick/Scrolls/blob/main/docs/letter-reader.md) [10].

**Limitations on redistributed artifacts:** Raw intermediate detection dumps (including the `1,760` archived detection sets and the `1,237`-pair recount scripts), Reader A–E checkpoint files, synthetic stimulus arrays, unpublished coordinate tables, and internal review logs are retained offline rather than redistributed here. Reader V5 weights and maps carry non-commercial (**CC BY-NC 4.0**) terms. One embargoed-scroll subsection from the internal manuscript (former Section 4.7) is omitted pending organizer publication clearance through 25 June 2027.

**Data attribution & license:** Scroll-derived data, statistics, and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [25].

## References

Entries 1–24 were opened on 27 or 28 December 2026, as the page itself, its record or an abstract; entry 25 provides the mandatory EduceLab-Scrolls open-data citation.
1. Clifford Seth Parker, Stephen Parsons, Jack Bandy, Christy Chapman, Frederik Coppens, William Brent Seales (2019). From invisibility to readability: Recovering the ink of Herculaneum. PLoS ONE 14(5):e0215775. https://doi.org/10.1371/journal.pone.0215775
2. Frédéric Gosselin, Philippe G. Schyns (2003). Superstitious Perceptions Reveal Properties of Internal Representations. Psychological Science 14(5):505-509. https://doi.org/10.1111/1467-9280.03452
3. Cory A. Rieth, Kang Lee, Jiangang Lui, Jie Tian, David E. Huber (2011). Faces in the Mist: Illusory Face and Letter Detection. i-Perception 2:458-476. https://doi.org/10.1068/i0421
4. Richard Henderson (2013). Avoiding the pitfalls of single particle cryo-electron microscopy: Einstein from noise. PNAS 110(45):18037-18041. https://doi.org/10.1073/pnas.1314449110
5. Vesuvius Challenge (2026). 2027 First Letters Prize (archived rules). scrollprize.org. https://scrollprize.org/2027_first_letters
6. Vito Mocella, Emmanuel Brun, Claudio Ferrero, Daniel Delattre (2015). Revealing letters in rolled Herculaneum papyri by X-ray phase-contrast imaging. Nature Communications 6:5895. https://www.nature.com/articles/ncomms6895
7. Zhiqiu Lin, Jin Sun, Abe Davis, Noah Snavely (2020). Visual Chirality. CVPR 2020, 12295-12303. https://openaccess.thecvf.com/content_CVPR_2020/html/Lin_Visual_Chirality_CVPR_2020_paper.html
8. Joshua E. Elias, Steven P. Gygi (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. Nature Methods 4:207-214. https://doi.org/10.1038/nmeth1019
9. Joshua E. Elias, Steven P. Gygi (2009). Target-Decoy Search Strategy for Mass Spectrometry-Based Proteomics. Methods in Molecular Biology (chapter 5). https://doi.org/10.1007/978-1-60761-444-9_5
10. Chase Hendrick and contributors (2026). Scroll Text Reader (docs/letter-reader.md in the Scrolls repository). Software, GitHub, Apache-2.0. https://github.com/ChaseHendrick/Scrolls/blob/main/docs/letter-reader.md
11. Vesuvius Challenge (no date). 9 µm ink detection (model card, scrollprize/ink_9um). Hugging Face. https://huggingface.co/scrollprize/ink_9um
12. Domenico Russo (2026). Reader V3: clearer letters on scrolls it has never seen. Model and code, GitHub, MIT. https://github.com/DomRusso2/reader-v3
13. ruiconte (2026). ink-swarm: Argus V3, ink detection on native 9 um scans. Software and weights, GitHub and Hugging Face, MIT. https://github.com/ruiconte/ink-swarm
14. Domenico Russo (2026). Reader V5: whole rows of letters on sheets it was never trained on. Model and code, GitHub and Hugging Face, weights CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
15. Mathias Seuret, Isabelle Marthot-Santaniello, Stephen A. White, Olga Serbaeva Saraogi, Selaudin Agolli, Guillaume Carrière et al. (2023). ICDAR 2023 Competition on Detection and Recognition of Greek Letters on Papyri. ICDAR 2023, LNCS 14188, 498-507. https://doi.org/10.1007/978-3-031-41679-8_29
16. Belinda Phipson, Gordon K. Smyth (2010). Permutation P-values Should Never Be Zero: Calculating Exact P-values When Permutations Are Randomly Drawn. Statistical Applications in Genetics and Molecular Biology 9(1):39. https://doi.org/10.2202/1544-6115.1585
17. nerln, with replies by Bullo27 and others (2026). [data QA] PHerc0139 w045/w046 duplicate substantially the same traced surface. GitHub issue ScrollPrize/villa 1547. https://github.com/ScrollPrize/villa/issues/1547
18. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. (2026). Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2). https://arxiv.org/abs/2606.29085
19. Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, Aaron Roth (2015). The reusable holdout: Preserving validity in adaptive data analysis. Science 349(6248):636-638. https://doi.org/10.1126/science.aaa9375
20. Hendrick Research (2026). Vesuvius Findings: Published Benchmarks and Their Limits. hendrickresearch.com. https://www.hendrickresearch.com/vesuvius/findings/
21. Lucas Wiman (2026). Stichos and Prognos: ink detection and letter-guided depth focusing. Software, GitHub. https://github.com/lucaswiman/stichos
22. Colin Robinson (2026). ink-placebo-check: a pre-registered audit of ink-detection models on PHerc. 1667. Software, GitHub, MIT. https://github.com/colinrobinson-labs/ink-placebo-check
23. cabbry (2026). first-letters-field-notes: triage and false-positive controls for ink readings. GitHub. https://github.com/cabbry/first-letters-field-notes
24. Erwin Nieuwlaar (2026). ink9um-dense-native: Native ink detection, measured and hardened. Software, GitHub and Hugging Face. https://github.com/Nieuwlaar/ink9um-dense-native
25. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales (2023). EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
