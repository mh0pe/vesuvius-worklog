# Repeatability of candidate letter identifications after retracing Herculaneum papyrus in the same scan

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/08-repeatability-of-letter-identifications-after-retracing.tex) · [PDF](pdf/08-repeatability-of-letter-identifications-after-retracing.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the repeatability evaluation of `48` registered candidate letter positions across 22 Herculaneum scrolls, paired-face and depth-radius analyses, direct surface-normal displacement measurements across 12 recovered regions, the controlled recut comparison of `44` previously identified reference letters and `21` presumed blank-back marks, and the six-site `PHerc. 172` independent-start tracing attempt. Historical references naming one embargoed training specimen used during training of the Greek letter classifier have been generalized to "an embargoed training specimen" pending organizer publication clearance through 25 June 2027; no measurements on that specimen are reported here. Follow-up checks remain incomplete: cutting all 48 letters with the common procedure (`08.01`), independent face/position labelling for the storage-convention audit (`08.03`), and recovering first-cut grids for 12 additional permitted regions (`08.04`) are **Partial**, while a newly drawn multi-scroll cohort of 100 false-mark controls (`08.02`), a usable independent `PHerc. 172` trace clear of training areas (`08.05`), and blinded papyrological reading of the second maps (`08.06`) are **Blocked**.

## Abstract

Recutting a scan of a closed papyrus roll is used to assess candidate letter identities. We estimated how often a proposed identity recurs and compared recurrence for letters with a reference reading and marks on presumed blank backs. Across 22 Herculaneum scrolls, 11 of 48 candidate letters with usable second cuts at their registered locations received the same identity (22.9%, 95% interval 13.3–36.5%). A depth-by-depth audit found that seven of ten candidates in one storage convention met the opposite-face criterion at three or more offsets. In 11 of 12 regions with both grids available, the median separation along the local surface normal was below one voxel. Five registrations disagreed with the original search records. Excluding them gave 11 of 43. In a separate comparison using one recutting procedure, 25 of 44 previously identified reference letters repeated (57%), as did 5 of 21 back marks (24%). The ratio of repeat rates was 2.39 (95% interval 1.06–5.35). Its lower bound fell below the prespecified requirement of 2, leaving the evidential value of a repeat unresolved. Among faint marks, 2 of 9 reference letters and 5 of 18 back marks repeated. Most reference letters came from a scroll represented in both ink readers’ training data. A later tracing attempt on PHerc. 172 produced no usable two-direction cut at six sites and yielded no letter scores. Recutting measures sensitivity to sampling and tracing within a shared scan. Neither a repeated name nor a failed repeat settles the letter’s identity.

**Keywords** · papyrology, repeatability, image registration, blinded assessment, negative controls

## 1. Introduction

In virtual unwrapping, a surface traced through X-ray computed tomography (CT) provides the sampling coordinates for an ink map, from which readers identify candidate letters. The original work on learned ink detection noted that earlier proposals of letters in closed rolls lacked confirmation [1]. A subsequent complete reading required close correspondence between surface and sheet, stability of letterforms across renderings, and independent papyrological assessment [2].

It is tempting to use the second condition alone: cut and read again, and call the letter confirmed or refuted. One contest participant compared whole ink maps of one place on two meshes and reports correlations of .69 and .74 on a prize-winning line, against about .12 when one mesh is moved by half a letter [3]. That test gives no rate for proposed letters. The letter prize rules ask for no quantitative null test [4].

The reports reviewed here provide no repeat rate for individual candidate letters. An earlier project account classified four proposals in five as failures. We distinguish letters without a usable second cut from letters that received a different or inconclusive second reading.

## 2. Data

**Observations.** A *cut* comprises a locally traced surface and the ink maps sampled along it. A *scan step* is one voxel. The *read side* is the face recorded as written. A *proposed letter* is a model-assigned identity on an ink map. No papyrologist has confirmed the candidate letters evaluated here. We report aggregate outcomes.

**Scans.** All are public scans of the Vesuvius Challenge [5].

**Table A. Scan characteristics and number of eligible letters.**

| Voxel, energy | Scrolls (letters) | Letters |
|---|---|---|
| 7.91 µm, 53 keV | PHerc. 172 (2) | 2 |
| 8.14 µm, 99 keV | 1756p (1) | 1 |
| 8.64 µm, 116 keV | 343 (10), 800 (1), 1218 (1) | 12 |
| 9.36 µm, 113 keV | 1545, 211, 500P2 (3 each), 125, 139, 257, 358, 826 (2 each), 191, 846A, 846B, 1203 (1 each) | 23 |
| 9.60 µm, 78 keV (2.4 µm scans at quarter resolution) | 1451 (4), 332, MANB (2 each), 1299, MAN5 (1 each) | 10 |

**Networks.** Two public ink readers, Reader V3 [6] and Reader V5 [7], drew every map. The public label set behind V3 holds parts of PHerc. 172, 139 and 500P2 (and of 9B, 814 and 343P) [8]; V5 learned from it and from 846A [7]. Eight of the 48 letters lie on these four scrolls; the registrations flag only 172 and 500P2. A letter reader made in this project names one of 24 Greek capitals. It was taught on photographs of papyri [9], printed columns of an embargoed training specimen and some letters graded by artificial intelligence (AI). The version used on PHerc. 172 never saw that scroll. The second cuts followed public surface predictions (maps in which a model marks sheet surfaces) for 45 letters and the raw scan for three.

**Letters with a known reading.** There are 148: 140 of the last column of PHerc. 172, whose preliminary reading is not yet released for academic transcription [10], and eight on PHerc. 343, read for a contest prize. Iota is left out, since any upright fibre passes as one; 136 remain. A weaker key covers 62 shapes on PHerc. 814 and 19 on PHerc. 841, named by our letter reader on a sharper scan.

**Development and evaluation sets.** The naming rule was written for letters on PHerc. 1545 and 257, which hold five of the 48. Its .50 limit had been chosen for another test, on maps of PHerc. 9B and 814. It was used unchanged on all 22.

## 3. Methods

**The second cut.** The first surface around a letter was the reference. The program tilted the working plane by up to 6 degrees, turned it by 7 or 9 degrees and cut a slab of the scan that was blank more than about 24 steps from a smooth fit of the first surface. Tracing started 0.9 mm or more from the letter, within 3.5 steps of the first surface (4.5 on the raw scan). The best of several tilts was kept, without using ink. A cut was accepted if at least 75% of it lay within 8 steps of the first surface, the median distance along the normal was at most 4 steps, at most 15% lay on another layer, 98% of normals agreed and 80% of the planned area was covered. Both ink readers drew each accepted cut at five depths (0, 4 and 8 steps to either side) and both faces.

**Repeat criterion.** Across the ten maps of one face, a letter’s mean share must reach 0.50 and at least twice that of the runner-up. The letter must also lead for each ink reader separately and at three or more depths. The back must not receive the same identity. A repeat requires all these conditions for the letter proposed on the first cut.

**Timing of protocol decisions** (27 December 2026 unless stated, UTC):

**Table B. Timing of protocol decisions.**

| Item | Fixed | Changes |
|---|---|---|
| Naming rule | 24 December, 07:32 | None; two softer versions were tested on known letters and rejected |
| Round 1, geometry marks and rule | 05:35; maps drawn from 05:59; scores 06:32 | Tracing probably came first: the rental log has the tracing machine at 04:31 to 04:59 |
| Round 2, same marks | 17:42; scores 19:03 | Method changed after round 1: one letter to a cut about 5 mm wide, more tilts and filters. It retried failed and misplaced cases and added letters |
| Classes in Table 2; Table 4 | after the scores; after a first count on known letters | |
| Distances (4.3), Table 5, outside reading | this paper, not registered | |
| Control cut (4.6) | 28 December, 02:56; job taken 03:11; program and details 03:20 | One mark moved between groups before the job was filed. How PHerc. 172 is read (both ink readers, letter reader, which of two overlapping cuts) was written at 05:12. The counts of the other groups and its own count with one reader were known by then |

The times are the files' own stamps.

**Classification of second maps.** The ink share of a face is the part of the cut where the mean of both readers is at least one half, averaged over the depths. *Read side*: at least 2% there and more than twice the other face. *Other side*: the reverse. *None*: under 2% on both. *Alike*: the rest.

**Repeats between depths.** To stand in for a second cut, we read each depth of the known letters as a separate look (both ink readers averaged, the same share marks, first on each) and asked how often a name at one depth returns at another. We did the same for *scrambled* letters, whose quarters are exchanged by lot, and for backs. The stored shares use an ink level set by the sheet's own back.

**Independent starts on PHerc. 172.** A later test used the original mesh to locate six sites and started a fresh path at each flank in the raw scan. It required a trace in measured CT clear of neighbouring layers and a check of the winding. Before reading ink, the test areas also had to be clear of the training footprints of both readers. It used separate starts and a different unit of analysis from the registered second-cut comparison.

**Statistical analysis.** The unit of the main comparison is the letter or candidate mark. We report 95% Wilson intervals for proportions unless otherwise specified. Depth pairs drawn from one letter share the same CT data and identity. For the depth comparison in Table 5, the resampling unit is the letter.

## 4. Results

### 4.1 Repeat rate among registered candidates

**Table 1.** Second cuts, without one letter on a scroll the project keeps sealed.

| | Round 1 | Round 2 | Both |
|---|---|---|---|
| Letters registered (attempts) | 57 | 47 | 104 |
| Cut failed the geometry marks | 24 | 19 | 43 |
| Cut missed the letter | 6 | 2 | 8 |
| Read, but cut at a wrong place | 5 | 0 | 5 |
| **Read at the right place** | **22** | **26** | **48** |
| **Named the same again** | 3 | 8 | **11** |
| Share, % | 13.6 (4.7 to 33.3) | 30.8 (16.5 to 50.0) | 22.9 (13.3 to 36.5) |

Of approximately 70 registered candidates, 48 distinct letters yielded usable cuts. PHerc. 343 contributed ten of these letters and four of the 11 repeated identifications. Resampling whole scrolls gave an interval of 9.5% to 34.5% for the repeat rate.

The five misplaced cuts are faults of the registration: for places outside the stored surface it silently used the middle of the sheet, 4 to 85 mm away. All five were cut again in round 2. Another group of agents reports a second fault. For five more of the 48, four on PHerc. 1451 and one on 1545, the registered place lies 15 to 100 mm from the place in the hunt's own record. Which is right is not settled. None of the five was named again; without them it is 11 of 43 (25.6%, 14.9 to 40.2).

The second look does carry a signal: the first letter led again, at any share, in 19 of the 48. Names exchanged by lot give 4.6, and none of 20,000 exchanges reached 19.

### 4.2 Distribution of ink across the two faces

**Table 2.** The 48 letters by ink on the second cut.

| Ink | Letters | Named again | First letter leads |
|---|---|---|---|
| Read side | 26 | 11 | 16 |
| Other side | 11 | 0 | 3 |
| Alike | 6 | 0 | 0 |
| None | 5 | 0 | 0 |

In 22 of the 37 failures there was no clear ink where the letter was looked for. The other 15 had 6 to 23% ink there. Classes and names come from the same maps, so 11 of 26 is no survival rate.

Some maps may have been read from the wrong side. Files store the faces in two ways. Of ten letters stored one way, seven had their ink on the other side and none was named again; of 38 stored the other way, four and 11 (Fisher p = .0004 for the ink, tested after seeing it).

Reanalysis of the five depth scores showed that seven of the ten candidates in the first storage convention met the opposite-face rule at three or more offsets. Only two had a larger back than written-face ink fraction at every offset. Among the five candidates with mean ink below 2% on both faces, three reached 2% on at least one face at one or more depths. These summaries apply to ink coverage across a cut. They do not establish a reversed face or the presence of a letter.

**Ink near the registered location.** The two groups overlapped at one position, leaving 14 distinct locations. Reassembling the maps reproduced all 140 recorded fractions across two faces and five offsets. We repeated the calculation within a 1 mm radius of the projected centre, requiring at least 20 pixels with support from both readers at each depth. Six of the ten candidates still showed at least 2% coverage on the opposite face and more than twice the nominal coverage at three or more depths. Four of the five low-ink cases remained below 2% on average on both faces. Reader V5 covered the projected centre itself in 13 of 14 cases. At radii of 0.5, 1.0 and 1.5 mm, respectively, the opposite-face rule held in five, six and seven of the ten cases. The same five met it at all three radii. The same four low-ink locations remained below 2% at every radius. The apparent side imbalance therefore depends in part on the sampled area. Independent face labels would be needed to diagnose a reversal.

### 4.3 The second surface nearly coincides with the first

Project notes put the second cut "about 3 scan steps" from the first. That is the distance from the letter's centre to the nearest point of a grid spaced 8 steps apart. In the middle of a cut it is 2.85 steps even if both surfaces coincide; the median is 3.0.

The distance along the sheet's normal is much smaller. For round 1 it is stored: over the 20 cuts that hold its 22 letters the median is 0.34 steps (0.20 to 1.47), about 3 µm, and for the 12 letters without clear ink on the read side 0.33. The initial round 2 summary recorded this distance for one cut (2.2 steps), so we first took the grid part out of the distance at each letter. That gives a median of 0.64 steps, below 2 for 23 of the 26 letters and 2.9 to 6.8 for the other three. It is probably too high: on seven letters of round 1 this way gives a median of 0.8 where 0.36 is stored. The three far ones are the three cuts traced on the raw scan, and none was named again.

The project's guide of 25 December allows a cut at another slant, but says that two maps of one surface are no second tracing and treats surfaces within one step as one. By that measure 21 of 22 letters in round 1 and an estimated 16 of 26 in round 2 got no second surface, eight of the 11 named again among them. So *second cut* here means a second run, not a second surface.

Where the ink vanished, a different depth is an unlikely cause, except in those three. The tilt, the narrow cut, a confused side or a wrong position file could explain it.

The closeness is built in: slab, starting point and acceptance marks all come from the first surface. Without that guide the tracer stayed on its turn in three of six traces on PHerc. MANBp and none of 20 on PHerc. 841 and 814 (11 could not be judged).

**Direct measurement on recovered surfaces.** The 14 archived bundles contained 31 patches, including all 26 eligible second cuts. Restoring the original archive layout reproduced all 14 recorded checksums without modifying any surface data. We excluded two positions with use restricted to reading. For the other 24, the median distance from the registered centre to the nearest point on the new grid was 2.87 voxels. The median absolute projection of that displacement onto the local surface normal was 0.66 voxels, with 15 of 24 below one voxel.

Eight first-cut grids on six scrolls reproduced the registered centres and point counts for 12 target regions. For each original point we sought the nearest valid point on the second grid within 24 voxels and projected the displacement onto its normal, estimated by finite differences. A match with a defined normal was available for 33,163 of 33,676 points. The median absolute projection within each region ranged from 0.12 to 1.06 voxels. Eleven regions had medians below one voxel and the median across regions was 0.67. The additional PHerc. 332 grid matched all 2,809 target points, with a median projection of 0.12 voxels. Six regions came from PHerc. 343. These regions may overlap and were selected by grid availability. The direct measurements support close local agreement in this subset. The value of 0.64 for all 26 remains an estimate.

### 4.4 The naming rule misses most letters that are there

**Table 3.** Letters with a printed reading, both ink readers, five depths.

| | Count |
|---|---|
| Named correctly | 56 of 136 (41.2%, 33.3 to 49.6) |
| Named wrongly | 2 of 136 (a third wrong name fell on an Iota) |
| Not named | 78 of 136 (57.4%, 49.0 to 65.4) |
| Correct letter leads, at any share | 85 of 136 (62.5%, 54.1 to 70.2) |
| Backs that get a name | 0 of 148 (0 to 2.5%) |
| Scrambled letters that get a name | 15 of 148 |

The rule rarely assigned an incorrect identity in this panel. More than half of the reference letters remained unnamed despite their higher ink coverage (10% to 65%, compared with a median of 8% and a maximum below 30% in the second cuts).

**Table 4.** Naming by ink share. The known letters (four scrolls, weaker key for two) were read with one ink reader.

| Ink share | Known letters | Named correctly | Second cuts | Named again |
|---|---|---|---|---|
| under 5% | 7 | 0 | 19 | 1 |
| 5 to 20% | 58 | 3 (5.2%, 1.8 to 14.1) | 24 | 7 |
| 20 to 30% | 40 | 8 (20.0%, 10.5 to 34.8) | 5 | 3 |
| 30% and more | 112 | 35 (31.2%, 23.4 to 40.3) | 0 | |

The two halves are not comparable as rates: the second cuts belong to letters picked by a first map, and they had two ink readers. But at their faintness the rule is mostly silent on real letters too.

The low false-call rate on the reference backs did not generalize to PHerc. 125. On 670 sheets, the rule assigned a name to 48 of 2,108 front marks (2.3%, 1.7 to 3.0) and 27 of 1,464 back marks (1.8%, 1.3 to 2.7).

### 4.5 Repeatability across sampled depths

**Table 5.** Marks named at one depth and named the same at another. Printed letters count only where the first name was right. A letter enters several pairs, so the ranges come from resampling letters.

| Marks | 4 steps away, middle three depths | 4 steps away, all five | 8 steps away, all five |
|---|---|---|---|
| Printed letters (136) | 192 of 255, 75% (68 to 81) | 250 of 412, 61% (55 to 66) | 136 of 295, 46% (39 to 53) |
| Scrambled letters (148) | 124 of 209, 59% (50 to 68) | 180 of 375, 48% (41 to 55) | 88 of 274, 32% (24 to 40) |
| Backs (148) | 4 of 17 | 6 of 31 | 0 of 24 |

A repeat 4 steps away is 1.27 times as likely for a printed letter as for a scrambled one (1.08 to 1.53; the same over all five depths), and 1.44 times (1.11 to 1.96) at 8 steps. That is weak evidence. Scrambled letters are real ink and stand for strokes that form no single letter, not for noise. Table 5 uses shifts of four or eight steps. A later PHerc. 172 sweep illustrates how much image data two depth readings can share. Its shift of two voxels retained 19 of 21 input planes from one scan. A name that survives a shift can therefore reflect the same CT structure in both windows.

Printed letters named rightly once were named again in 61 to 75% of cases after a move of 4 steps. The second cuts moved less and repeated in 11 of 48. Unstable first names, fainter letters or worse maps could each explain it. On a real second cut, printed letters repeat in 57% (4.6), a little below these depth steps.

### 4.6 Printed letters and false marks, cut a second time

One program cut four groups again, three on 28 December and the fourth the day before: from the raw scan, with the frame turned by 7 degrees, drawn with both ink readers, on both faces and at five depths. A place counts if papyrus fills four fifths of the 4.5 mm square around it and ink covers at least 2% of that on the face where the mark was named. This test was fixed before the maps and doesn't use the name. Unlike in section 3, the other face is not consulted, because one group lies on backs. Asked afterwards, it would strike one printed letter and no other mark (24 of 44; 2.29, 1.02 to 5.16).

**Table 6.** Marks that the naming rule had passed once, on the second cut. Printed letters count only where the first name was right.

| Group | Named once | Usable | Named the same again | First letter leads |
|---|---|---|---|---|
| Printed letters, PHerc. 172 (51) and 343 (5) | 56 | 44 | **25, 57% (42 to 70)** | 33 |
| Marks on the back of PHerc. 125, taken as false | 27 | 21 | **5, 24% (11 to 45)** | 12 |
| Marks on the front of PHerc. 125 | 36 | 23 | 6, 26% (13 to 47) | 16 |
| Front marks that had such a cut already | 12 | 11 | 5, 45% (21 to 72) | 11 |

**Relative repeat rate.** It is 2.39 times as likely for a printed letter as for a false mark (1.06 to 5.35). We had written that a repeat supports a letter if the lower end is above 2, and doesn't if the upper end is below 2. Neither holds, so there is no verdict. A miss is 0.57 times as likely for a printed letter (0.37 to 0.86). If one proposal in ten were real, a repeat would raise that to about one in five (11 to 37%), and a miss would lower it to about 6%.

**Ink strength may explain the gap.** Of the 35 printed letters with ink on 20% or more of the square, 23 came back. Of the nine fainter ones two did, against five of the 18 false marks that are as faint. Only three false marks had more ink, and none came back. We looked at this after the count, and the numbers are small. But 43 of the 48 letters lie below 20%, and there we see no sign that a repeat speaks for a letter.

**Front against back.** On PHerc. 125, marks on the front came back no more often than marks on the back (Fisher p = 1.0; with the 12 earlier ones 11 of 34, p = .56). Those 12 had been picked because they looked like letters, and their results were known, so they decide nothing. Nothing here shows more than chance among that scroll's proposals. With so few marks it isn't excluded either.

**The 48 letters.** Their 22.9% can't be set beside Table 6 as it stands, because 14 of them have under 2% ink on the second map. Without those it is 11 of 34 (32%, 19 to 49), between the false marks (p = .56) and the printed letters (p = .04, both compared after the fact). That doesn't make them false. They were cut by the older program, and their second maps are fainter than those of the printed letters (median ink of the 34 12% against 27%, over slightly different areas; false marks 10%). Another group cut eight proposed letters with the newer program, six of them from the 48: four of the eight came back.

**Wrong names come back too.** Four usable printed letters had been given a wrong name, three of them Iota, which Table 3 does not count as a name. Two got the same wrong name again. On the backs of PHerc. 172 the other group found 21 names with Reader V3, nearly all Iota, and 13 came back. Five of the 44 rightly named ones got another name on the second cut, two of them Iota. Four of the five false marks that came back carry one and the same letter, a shape that crossing fibres imitate. It is also the commonest name among the usable false marks (9 of 21). We saw that after the count.

**Sensitivity to duplication and cut selection.** Two false marks lie 2.1 mm apart on one sheet and may be one; without the second it is 4 of 20 and the ratio 2.84 (1.14 to 7.08). With Reader V3 alone the counts are 20 of 38 against 4 of 21 (2.76, 1.09 to 7.02). Where new cuts overlap, PHerc. 172 was read on the one with the most papyrus and the other scrolls on the nearest. With the most papyrus for all it is 26 of 45 against 5 of 21 (2.43, 1.09 to 5.43), and with Reader V3 alone 20 of 38 against 5 of 21 (2.21, 0.97 to 5.03). Another group of agents counted PHerc. 172 with its own program and Reader V3: 19 of 33, where ours gives 17 of 34. The new surfaces lay a median of 2.7 steps from the old ones on PHerc. 172, 1.7 on 343 and 1.1 to 1.4 on 125, measured over each whole cut. That is farther than the 0.3 and 0.6 of 4.3, and the false marks moved less than the printed letters.

A retrospective linkage checked seven archived anchors for a later eight-letter recut against the 48 usable registered positions. Eight registered candidates on the three represented specimens used the same acquisition and scale. No singleton anchor had exactly one registered candidate within the chosen eight-voxel radius. One anchor represented two letters. These recuts therefore add no individually verified outcome to Table 1 under this correspondence rule.

### 4.7 Other looks

**Two AI readers** saw shuffled, unlabelled pictures. Both gave the first letter on 9 of the 11 named again. On 33 of the 37 others both saw none, and on three both saw the first letter. They judged the same maps and are no second source.

**An outside reading.** One of the 37 failures lies where a contest participant has published a preliminary reading on a separate mesh (daviddemeij, PHerc. 846B, 22 December 2026). That reading agrees with our first cut and not with the second. It was a poor test: the letter's centre lay 0.3 mm from the edge of the second cut, about 60% of its box was inside, and the rule struck the new name because the back got it too. By date our agents could have known it; no record shows that they did. We have not matched the other 47 to outside readings.

**A second group of agents,** whose first pass came before it read the first group's results, judged 91 of its letters. It named 28 of the 70 that the first group still held (40.0%, 29.3 to 51.7) and 1 of the 21 it had withdrawn (4.8%, 0.8 to 22.7). So a repeated hunt sorts proposals to some degree. But the verdicts include the second cuts above, and 97 held letters got none.

**Independent starts on PHerc. 172.** Three of 12 starts yielded direct CT samples, and nine failed the starting checks. All three courses failed layer clearance and one also failed winding. Zero of six sites passed in both directions. The records also lacked evidence that the test areas were separate from V3 and V5 training. The team withheld all 20 planned reader planes. No letter could be scored in this job. The usable denominators in Table 6 remain 44 printed letters and 21 back marks.

### 4.8 Interpretation of repeat outcomes

**Table 7. Interpretation of repeat outcomes.**

| Outcome | It shows | It does not show |
|---|---|---|
| Named again | The name does not hang on the exact grid and tilt; 2.4 times as likely for a printed letter as for a false mark (1.06 to 5.35), but no difference shows among faint marks | That the letter is there: papyrus, scan and networks are the same, and a quarter of false marks come back |
| Ink, not named | The name is unstable at this ink strength | That it is false: 19 of 44 printed letters failed too |
| No ink, or ink on the other side | The first mark was not reproduced; side and position need checking | Anything about which letter it is |

## 5. Negative results and sources of error

- **The first headline** counted 11 of 54, with 43 letters "reverted". It included the sealed scroll and the misplaced cuts.
- **"They behave like real letters."** A note set 11 of 26 beside the 41% of Table 3. One group had passed before and the other had not.
- **A predicted number of passes,** from a curve on the known letters, ran the wrong way and is not used.
- **A first count of known letters** (44 right, 2 wrong†) used a letter reader taught on 140 of them and was withdrawn.
- **Softer rules.** One gave 51 right and 6 wrong with one ink reader, against 45 and 4. One with a tuned ink level gave 64 and 7 and named 49 of 148 scrambled letters.
- **First confidence:** 6 of 21 at a share of .60 or more, 5 of 27 below. Too few to say.

† From a report only; no raw table was opened.

## 6. Limitations

1. **A weak control.** Only 21 false marks could be used, all on PHerc. 125, and nobody has proved those backs blank. Of the 44 printed letters 40 lie on PHerc. 172, which taught both ink readers; that flatters their share. The 48 letters were cut by another program and not held to the ink test, so 22.9% and 57% are no like comparison.
2. **No independence.** Both looks share the scan, the ink readers, the letter reader and mostly the same surface.
3. **Selection.** About a third of the registered letters never got a usable cut. Round 2 changed the method and gave most survivors, within chance (Fisher p = .19).
4. **Transfer.** The miss rate rests on PHerc. 172 (129 of 136 letters), which taught both ink readers and whose printed reading was itself made from an ink map. On an unread scroll it is probably higher. The low false rate failed on PHerc. 125.
5. **After the fact.** Tables 2, 4 and 5, the side effect, the distances, the comparison of the 48 letters with Table 6 and the split by ink in 4.6 came after the scores.
6. **Embargoed training specimen.** We report no measurement on it, but the letter reader learned from printed columns of an embargoed training specimen. Publishing formal analyses of that scroll needs the organisers' permission until 25 June 2027.

## 7. Discussion

In the closest test [3], two meshes gave the same ink on a known line. The results do not conflict: clear ink may survive a new mesh although many letter names do not (4.6). The same author had blind AI reviewers screen 14,449 map tiles; unanimous votes did not predict legibility [11]. In [2], a stable letterform is one condition of three; our results show why it cannot stand alone. The nearest published letter score, a character recall of .23 to .47 on opened fragments [12], also misses more than half.

Repeated tracing is established in connectomics [13, 14], and large replication projects exist in psychology [15].

A subsequent geometric check on PHerc. 800 illustrates a further distinction. An independently reported position lay 0.146 voxel from a triangle on the first recut and 4.114 voxels from the nearest triangle on a second tracing. Local surface normals were nearly parallel, with absolute cosine above 0.998. The second tracing missed the two-voxel matching criterion. The comparison cannot decide whether the point contains ink. It adds no observation to the repetition rates.

At a different PHerc. 800 feature, two readers favoured the same letter at nominal depth but disagreed over the five-depth series. On PHerc. 211 the classifier favoured one letter on all six views of a selected probe. Those views use two readers and three depths on shared material. Neither observation supplies an independent letter label.

The later six-reader survey of PHerc. 211 and 800 illustrates why repeated proposals need a spatial unit. The 402 probes included 70 nonempty letter fields. Different reviewers could split the same shape into two marks or record competing identities for one mark. Their 41 source views also shared material. We therefore retained the original denominators and treated the later observations as candidate locations for an independent recut.

## 8. Conclusions

A repeated name was more common for previously identified letters than for marks on presumed blank backs, but the confidence interval for the ratio crossed the prespecified decision threshold. A failed repeat also occurred for 19 of 44 reference letters. Both outcomes depend on ink strength, and most printed controls came from a scroll used to train the ink readers. A larger comparison should use the same recutting procedure on known letters and back marks from several scrolls, with the analysis specified by ink-strength stratum before scoring.

## 9. Contributions and acknowledgements

Scans and surface predictions: Vesuvius Challenge (**CC BY-NC 4.0**, with mandatory citation of **EduceLab-Scrolls**, Parsons et al. 2023, `arXiv:2304.02084` [12]); the surface model is by the winners of its surface contest. Reader V3 (MIT) and Reader V5 (weights CC BY-NC 4.0): Domenico Russo. Printed readings: papyrologists working with the Vesuvius Challenge. Outside reading: the participant named in 4.7. All else, this text included, was made by AI agents under the direction of the project lead; the second cuts are by a second group of agents.

## 10. Data and code availability

**Public code, models, and datasets:**
- Hunt protocol, second-cut workflow, and negative-control scripts: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Companion Greek letter classifier (B2): [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) (subject to model-card terms).
- Public changelog, companion preprints, and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- External public data and models used in the study: Vesuvius Challenge CT scans [5] (**CC BY-NC 4.0**), public surface predictions, Reader V3 [6] (MIT), Reader V5 [7] (weights **CC BY-NC 4.0**), `reader-v2-labels` [8], and the meshes under the known reference letters.

**Limitations on redistributed artifacts and scope:** Raw intermediate run logs, internal replay scripts, session rental logs, registrations and distance summaries containing private messages, second-cut output maps, Reader V5 maps for commercial use, and coordinates or proposed readings on unread scrolls (which require the organisers' written approval) are retained offline rather than redistributed here. Two surface positions restricted to reading were excluded from the direct grid-displacement comparison. No measurements on the embargoed training specimen are reported; its name has been generalized pending organizer publication clearance through 25 June 2027.

**Data attribution & license:** Scroll-derived data and measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [12].

## References

1. C. S. Parker, S. Parsons, J. Bandy, C. Chapman, F. Coppens, W. B. Seales. 2019. From invisibility to readability: Recovering the ink of Herculaneum. PLoS ONE 14(5):e0215775. https://doi.org/10.1371/journal.pone.0215775
2. G. Angelotti, S. Parsons, F. Nicolardi, Y. Nader, S. Johnson, D. Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2). https://arxiv.org/abs/2606.29085
3. protonjls (GitHub handle). 2026. vesuvius-first-letters: crosscheck, bandscreen and other tools. Software, GitHub, MIT. https://github.com/protonjls/vesuvius-first-letters
4. Vesuvius Challenge. 2026. 2027 First Letters Prize (archived rules). scrollprize.org. https://scrollprize.org/2027_first_letters
5. Vesuvius Challenge. 2026. Vesuvius Challenge - CT Scans of Herculaneum Papyri. Data, Registry of Open Data on AWS, CC BY-NC 4.0. https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
6. D. Russo. 2026. Reader V3: clearer letters on scrolls it has never seen (model and code). Software, GitHub, MIT. https://github.com/DomRusso2/reader-v3
7. D. Russo. 2026. Reader V5: whole rows of letters on sheets it was never trained on (model and code). Software, GitHub and Hugging Face, weights CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
8. D. Russo. 2026. reader-v2-labels. Dataset, Hugging Face. https://huggingface.co/datasets/domenicor046/reader-v2-labels
9. M. Seuret, I. Marthot-Santaniello, S. A. White, O. Serbaeva Saraogi, S. Agolli, G. Carrière et al. 2023. ICDAR 2023 Competition on Detection and Recognition of Greek Letters on Papyri. ICDAR 2023, LNCS 14188, 498-507. https://doi.org/10.1007/978-3-031-41679-8_29
10. Vesuvius Challenge. 2025. Column of text from PHerc. 172 (Scroll 5). Newsletter, 11 September 2025. https://scrollprize.substack.com/p/column-of-text-from-pherc-172-scroll
11. protonjls (GitHub handle). 2026. Band-screen campaign: 33 bands on 11 First Letters scrolls. Data and software, GitHub. https://github.com/protonjls/vesuvius-first-letters/tree/main/results/bandscreen-campaign
12. S. Parsons, C. S. Parker, C. Chapman, M. Hayashida, W. B. Seales. 2023. EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
13. M. Helmstaedter, K. L. Briggman, W. Denk. 2011. High-accuracy neurite reconstruction for high-throughput neuroanatomy. Nature Neuroscience 14:1081-1088. https://doi.org/10.1038/nn.2868
14. C. M. Schneider-Mizell, S. Gerhard, M. Longair, T. Kazimiers, F. Li, M. F. Zwart et al. 2016. Quantitative neuroanatomy for connectomics in Drosophila. eLife. https://pmc.ncbi.nlm.nih.gov/articles/PMC4811773/
15. Open Science Collaboration. 2015. Estimating the reproducibility of psychological science. Science 349(6251):aac4716. https://doi.org/10.1126/science.aac4716
