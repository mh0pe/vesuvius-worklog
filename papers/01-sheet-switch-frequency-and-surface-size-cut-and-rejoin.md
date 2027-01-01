# Sheet-switch frequency and surface size after cutting and rejoining traces of carbonized papyrus

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.tex) · [PDF](pdf/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.pdf)*

> **Public Preprint Scope Note:** This public preprint presents the four-arm equal-area cut-and-rejoin evaluation on `PHerc. 1299`, `1451`, `1545`, and `332`, switch-definition and single-trace sensitivity analyses, collection-level summaries, wrapping-film and gap-join evaluations, the local `PHerc. 332` seam replay, and the `PHerc. 343P` local acceptance rule. One subsection from the internal draft comparing local sheet followers on an embargoed specimen (`Section 4.8` and its accompanying table, together with related notes and two restricted collection identifiers) has been omitted pending organizer publication clearance through 25 June 2027. Follow-up validation checks remain incomplete: full-window paired step tables and the five-arm comparison across all four scrolls (`01.01`, `01.02`) and blinded human adjudication of disputed steps (`01.03`, zero human verdicts) are **Partial**, while a complete turn-numbered four-arm evaluation on `PHerc. 172` (`01.04`) and an independent non-VC3D whole-scroll follower evaluation (`01.05`) are **Blocked**.

## Abstract

Automatic traces of carbonized papyri can cross from one layer to another. We tested whether cutting a trace where a second trace disagrees reduces these switches, and whether rejoining restores usable sheet size. Both traces came from different model predictions on the same X-ray computed tomography scan. We compared four procedures at equal retained area on four scrolls. The prespecified test required at least a halving of switch frequency and a 1.5-fold increase in area-weighted median sheet size on all three designated scrolls. PHerc. 1299 and 1451 met both criteria. PHerc. 1545 missed the size criterion (1.41-fold), and the additional scroll, PHerc. 332, missed both. Estimated switches fell from 0.566–1.324 to 0.306–0.415 per 100 reference steps across the four comparisons. Cutting accounted for most of this reduction, while the combined procedure retained 16–34% less traced area than the original. In a separate raw-scan review on PHerc. 172, 51 of 166 gap courses passed a geometric screen. The physical layer test failed on all 39 intact controls, leaving the proposed repairs unresolved. Blinded human assessment of the original switch counts remains necessary.

**Keywords** · virtual unwrapping, papyrus, sheet tracking, segmentation errors, blinded validation

## 1. Introduction

A carbonized roll can be read from X-ray computed tomography (CT) only after its sheet has been followed through the scan and laid flat [1]. The complete unwrapping of PHerc. 1667 took about 25 hours of manual annotation a turn, and its authors name sheet switches, mergers and holes in pressed regions as the main geometric obstacle [2]. Automatic growth still needs correction by a person [3].

We speak of a **sheet change** when a traced surface leaves the sheet it follows and goes on along a neighbour.

The idea is known from tracing neurons. Januszewski et al. keep every split that either of two segmentations makes, then join the pieces [4]. When Li et al. combine five segmentations, a merge error survives only if all inputs share it [5]. Joining pieces from the strongest link down, under links that forbid a join, is published too [6]. On scrolls, public programs already drop or cut where their evidence contradicts itself [7, 8, 9, 10]. Independently written programs fail together more often than independence predicts [11], so a second trace helps only where it fails in other places than the first.

We asked how much cutting alone reduces sheet switches and how much rejoining restores sheet size. We compared all four combinations of cutting and joining at matched retained area, using the same original trace for each comparison.

## 2. Data

**Table 1. Scans of the main test.** A slab is 768 slices; one starts every 576.

| Scroll | Scan | Grid used | Part | Role |
|---|---|---|---|---|
| PHerc. 1299 | 2.399 µm, 78 keV | 9.6 µm | whole, 22 slabs | test |
| PHerc. 1451 | 2.399 µm, 78 keV | 9.6 µm | 5 slabs | test |
| PHerc. 1545 | 9.362 µm, 113 keV | 9.36 µm | 5 slabs | test |
| PHerc. 332 | 2.399 µm, 78 keV | 9.6 µm | 5 slabs | shown whatever the result |
| PHerc. 814 | 2.399 µm, 78 keV | 9.6 µm | 1 slab | the cut was chosen here |

A dagger (†) marks a figure that rests on the project's written pages alone, with no raw table opened by us.

**Input images.** The first input was the public m7 surface prediction, thresholded at 0.2. The second was a published gap field with higher values on sheets than between them. Both models used the same scan, so image-specific errors could differ while acquisition errors remained shared.

**Tracer.** We ran HerculeX [12] separately on each overlapping slab. It assigns each patch a turn number by solving a weighted integer optimisation problem. A **turn** is one winding of the roll. Each original trace ends at the slab boundary, so joining can restore continuity lost through this division of the scan.

**Known pieces.** The answer key is ATLAS-30K [13], small ready-made patches of papyrus surface. Their maker calls the labels estimated and names neither the program nor the picture behind them, which may be the same prediction. They lie in cleaner places.

**Tuned and tested.** The four test scrolls took no part in choosing the cut, but they were not unseen. The join was developed on slabs of PHerc. 332 and 1299, and cut and joined sheets of all four had been counted on 24 and 25 December (0.22 to 0.31 changes in 100 steps†). A large fall was therefore expected.

## 3. Methods

**Cut.** We traced each scroll twice, once from each input image. For every point in the primary trace, we identified the secondary-trace piece and turn that lay within 4 voxels along its normal and 9 voxels along its surface. When two adjacent primary points shared no such piece and turn, we removed both points and all points within three graph steps. Connected components with shared support and at least 130 points were retained and allowed to regrow by at most three steps. Primary-trace regions with no secondary coverage were largely lost.

**Join.** Parts of neighbouring slabs that share at least 20 points, 80% of them with one turn offset, are linked, strongest first. Within a slab, parts are linked across the cut by the votes of both traces. A link is refused when the joined sheet would lie at two radii, or in the wrong order, in more than about 2 in 100 of the shared places.

**Counting changes.** A step runs 40 voxels, about 0.4 mm, along a known piece. It counts when a traced sheet lies within 4 voxels of the piece at the start, and at the end is either within 4 voxels or more than 6 off. In the second case it is disputed, and is one of three kinds:

- **jump:** another traced turn lies nearer to the piece there, within 6 voxels;
- **shift:** none lies nearer, and the trace is less than 10 voxels off;
- **open step:** everything else.

Either the reference patch or the trace can depart from the physical sheet. An automated judge compared surrounding raw-scan layers along both proposed paths. Continuation on the same layer preserves their alignment, whereas a switch displaces them by approximately one layer. We adjudicated up to 1,500 disputed steps per arm. Within each departure class we multiplied the number of disputed steps per 100 steps by the fraction of decided disputes attributed to the trace. Controls started at positions where reference and trace agreed and used the next traced sheet as the alternative path.

**Matched-area comparison.** We evaluated the original trace, cutting alone, joining alone, and cutting followed by joining. Each procedure started from the same primary trace. The kept area is the smallest of the four totals. Each arm keeps its sheets from the largest down until it holds that area. **Size** is the sheet size that half of the kept area reaches or passes. We resampled whole reference patches 2,000 times and recomputed the share of departures attributed to the trace in each resample.

**Prespecified criteria.** The rule and program were committed on 27 December 2026 at 22:37 UTC. The first slabs named on PHerc. 1451 held no known pieces, so at 22:47, before any count, the windows of 1451, 1545 and 332 were moved to where most of them lie. Results were committed at 23:04. A scroll passes when "both" has at most half the changes of the uncut trace, a 95% range of the difference below zero, and at least 1.5 times its size. The test passes when 1299, 1451 and 1545 all pass. The join has its own mark: 1.5 times the size of cutting alone for at most 0.10 more changes. The judge must be right on 85% of its controls.

**The usable limit, and its change.** Apart from this test, the project calls a set of sheets usable below a fixed limit. It was redefined after numbers had been seen.

**Table 2. The two definitions of the usable limit.**

| | First | Second |
|---|---|---|
| Fixed, 24 December 2026 | 06:55 UTC | 16:36 UTC |
| Counts, at the trace's fault | jumps, open steps and shifts | jumps and open steps |
| Limit in 100 steps | 0.5 | 0.50 |
| Fewest steps | 5,000 | 100,000 |
| Known when fixed | counts on 814 and 139 | split counts on 332, 343, 1203, 1218, 1451, 1545 |

The project lead decided the change, because a shift stays on the same papyrus. That may not always hold: on PHerc. 332 the raw scan showed air between trace and piece at 0.29 of the shifts, 0.57 of the jumps and 0.80 of true neighbouring sheets†. The four-arm test uses the second definition.

**Two later checks of joins across gaps.** Version 3 of a separate page-joining program first matched two drawn edges over at least 4 mm, with at most 1.5 voxels of offset and 6 degrees of turn. Nearby surfaces voted on whether the edges lay on one layer. A weak join reopened if the piece's other seams crossed onto another layer. Where the pieces also connected through a second route, arrival at the same place supported the join and arrival elsewhere contradicted it. The limits had been set on seven scrolls. We use their development counts here. The archived summary pools the remaining scrolls and does not give a separate evaluation for the permitted subset.

On PHerc. 172 a later review followed raw CT profiles across selected gaps from each bank, without steering towards the opposite endpoint. The two directions used the same scan. A geometric screen checked landing, agreement along the course, correlation and sheet normals. The physical test also required the density profile to distinguish the central layer from both neighbours. Intact courses with mesh support provided a check on that test.

**Local acceptance on a different fragment.** We also evaluated an independently specified way of deciding which links to retain on PHerc. 343P. The rule required at least half of 20 or more judged locations within 192 voxels on the same page to be accepted. The original sample comprised 22 of 43 eligible blocks, each evaluated as scanned and with artificial closure of gaps. We used seven published reference sheets. This test assessed a local filter, separately from the cut-and-rejoin algorithm.

## 4. Results

### 4.1 Performance against the prespecified criteria

The prespecified test failed overall. PHerc. 1299 and 1451 met both criteria. PHerc. 1545 met the criterion for fewer sheet changes, but the sheet-size ratio was 1.41 against a target of 1.5. The additional scroll, PHerc. 332, missed both targets.

**Table 3. Changes in 100 steps at equal kept area.** Unit: a step on a known piece, 155,000 to 1,227,000 an arm. Steps overlap and are not independent.

| Scroll | Kept, cm² | Uncut | Cut only | Join only | Both | Fall, 95% range | Ratio (mark 0.5) |
|---|---|---|---|---|---|---|---|
| 1299 | 1,536 | 1.324 | 0.324 | 1.159 | 0.359 | 0.71 to 1.27 | 0.27 |
| 1451 | 795 | 0.848 | 0.313 | 0.799 | 0.324 | 0.33 to 0.73 | 0.38 |
| 1545 | 1,025 | 1.175 | 0.397 | 1.194 | 0.415 | 0.61 to 0.93 | 0.35 |
| 332 | 596 | 0.566 | 0.322 | 0.563 | 0.306 | 0.12 to 0.44 | **0.54, missed** |

**Table 4. Sheet size in cm², same arms.**

| Scroll | Uncut | Cut only | Join only | Both | Ratio (mark 1.5) | Traced area given up |
|---|---|---|---|---|---|---|
| 1299 | 0.86 | 0.14 | 1.63 | 1.79 | 2.08 | 32% |
| 1451 | 3.72 | 0.75 | 6.06 | 6.27 | 1.69 | 19% |
| 1545 | 1.41 | 0.23 | 2.43 | 1.99 | **1.41, missed** | 34% |
| 332 | 29.6 | 3.03 | 40.1 | 24.0 | **0.81, missed** | 16% |

### 4.2 Effects attributable to cutting and joining

**The cut lowers the changes.** Alone it leaves 0.31 to 0.40 in 100 steps; joining afterwards moves this by at most 0.04. **The join restores the size:** 7.9 to 12.8 times that of cutting alone, which meets its mark on all four scrolls. Joining without cutting gives the largest sheets on 1545 and 332 but keeps 88 to 102% of the changes.

**Dropping area is not the cause.** Brought to the same area by dropping sheets at random, the uncut trace still has 1.32, 0.83, 1.38 and 0.55 changes (mean of 20 draws). Against sheets drawn that way, "both" has 3.1, 2.5, 2.1 and 1.1 times the size.

### 4.3 Sensitivity to the definition of a sheet change

**Table 5. Changes in 100 steps under both definitions.**

| Data | Compared | First | Second |
|---|---|---|---|
| 814, one slab (development) | uncut, cut | 1.76 to 0.43 | 1.30 to 0.28 |
| 1299, one slab | uncut, cut | 2.24 to 0.75 | 1.29 to 0.37 |
| 125, joined | one trace cut by the raw scan, two traces | 1.84 to 1.14 | 0.78 to 0.47 |
| 191, joined | one trace cut by the raw scan, two traces | 1.31 to 0.80 | 0.67 to 0.42 |
| 358, joined | one trace cut by the raw scan, two traces | 1.22 to 0.62 | 0.53 to 0.25 |

In each row the relative fall differs by less than 5 points between the definitions. Six two-trace scrolls have files that hold the three kinds apart: 125, 191, 358, 813, 826 and 1218. By the first definition none is usable (0.62 to 1.14). By the second five are (0.21 to 0.47). PHerc. 826 reads 0.45, but on 42,171 steps, too few by the rule, so it cannot be told. The one-trace count of 191 has only 28,893. PHerc. 125 first read 0.51; a recount with four times as many judged places, declared beforehand, gave 0.47. The four arms were not reported under the first definition.

### 4.4 Area retained with a second trace

A simpler cut takes out every point where the gap field falls below a fixed limit, with no second trace. On the development slab of 814 it reaches the same rate, 0.27 against 0.28, but keeps 203 against 249 cm², with half of it in parts of 0.23 against 0.46 cm². On eleven slabs of PHerc. 1451 it keeps 69% of the traced area, and two traces keep 80%. By the first definition both cuts gave the same rate on PHerc. 332 once joined (0.60 and 0.61†), and two traces a slightly lower one on two slabs of 1299 (0.75 and 1.15 against 0.86 and 1.37†). The second trace retained more area in larger pieces. These comparisons do not resolve whether it further reduced switch errors.

The raw scan can also serve as witness for a single trace. Against that, two traces gave 2.6, 3.4 and 3.8 times the joined area on 125, 191 and 358 (rates in Table 5), 2.2 to 2.4 times on 1451 and 1203†, and 1.1 times on 332†. This is not an equal-area test.

### 4.5 Over the collection

By 25 December 2026, 07:40 UTC, one recipe had given 36,194 cm² of joined sheets on 23 rolls and fragments, 14 of them with two traces (32,136 cm²). Three have no rate (5,913 cm²): PHerc. 500P2 and 343P have no known piece, and the pieces of PHerc. 800, which exist, were not used for that count. PHerc. 826 and one additional specimen (identifier omitted) have too few steps. Three one-trace sets (PHerc. 846A, MAN5, and one additional specimen with identifier omitted, 933 cm² combined) used a looser limit that had failed on PHerc. 1203. PHerc. 257 failed at 0.59† and is not in the sum.

We also counted 13 public whole-roll sheet sets made with the same tracer [14], uncut, one window each. The eleven with enough steps read 0.66 to 3.06 by the second definition, so none is usable. The gap field limit brought two of them, PHerc. 1545 and 1203, from 1.02 to 0.15 and from 1.42 to 0.27, in parts of at most 3.0 cm².

### 4.6 Wrapping film

The largest "sheet" of a fresh trace can be wrapping instead of papyrus. The rolls are scanned in Teflon film [15], and the tracer follows it. In the first set 22 of 692 joined sheets on seven scrolls were film, 297.7 of 6,833.5 cm², among them the four largest of PHerc. 1545 and the two largest of 1218. Counts of sheet changes cannot see it, because no known piece lies on film. It is not the empty space reported for the public predictions [16, 17]: our test asks for a bright band with air on one side. The test's limit was set after film had been seen, and its misses are unknown.

### 4.7 Do the edges of a gap belong together?

The following version 3 and raw CT counts are taken from the respective study reports (†). On the seven scrolls used to set the version 3 limits, the rule joined 97 gaps supported by a second route, left eight supported gaps open and stopped the one contradicted gap. With only one contradiction in the development set, this gives little information about accepting a wrong join. On PHerc. 139, outside that set, restoring one 3 cm² surface changed where 40 of 630 pages were cut. Four previous joins disappeared and five appeared. For a gap with no second route, the error rate is unknown.

The raw CT review on PHerc. 172 tested 166 gap courses, some overlapping. Of these, 162 reached both ends in both directions, 99 also agreed along the course and landed within two voxels, and 51 passed the full geometric screen. No course passed the physical layer test. Among 39 intact controls, 20 passed the geometric screen and none passed the physical one. Failure on intact courses means a failed test cannot establish a tear. Agreement of the two paths in the same scan was insufficient to confirm a repair.

### 4.8 Local sensitivity analysis on PHerc. 332

**Coverage of the archived trace crops.** To determine whether the saved examples could support blinded review or an additional cutting rule, we applied the published step-matching geometry to the primary trace in both PHerc. 332 crops. The respective height intervals contained 27 and 21 reference pieces. None had a node within the permitted tangential and normal distances of a traced point in its crop, so neither crop contributed a scored step. Reference pieces can extend over both intervals. The two small examples therefore supplied no evidence on the effect of the gap-field cut.

**Recovery of the larger PHerc. 332 traces.** After this check, we recovered both original input traces for five consecutive slabs. We verified the archived checksums of all ten compressed files and the ten unpacked point clouds. We assigned each overlap to the nearer slab centre and reconstructed the uncut geometry. Its 14,622,428 retained points formed 1,268 sheets covering an estimated 706.9 cm². The area-weighted median was 17.88 cm² and the largest sheet was 74.0 cm². Repeating the two-trace cut on all five slabs retained 12,331,041 points in 2,835 pieces covering 596.2 cm². Their area-weighted median and maximum were 3.03 and 24.1 cm². The count, total area, median and maximum agreed with the archived values at the reported precision for both procedures. These checks reproduce the area comparison before rejoining. They do not validate the switch counts.

**Exploratory fifth procedure at one slab boundary.** We compared the four procedures with one that cuts on the gap field alone and then joins. To select the region independently of the outcomes, we centred a cube of 512 voxels per side on the middle of the overlap between the second and third slabs. Within that plane we selected the 512 × 512 footprint on a 64-voxel grid containing the most ATLAS reference points. We applied the same cuts and joins inside this cube, which truncates sheets at its borders. The fifth procedure smoothed the gap field over four neighbourhood iterations, kept components of at least 130 points at a threshold of 190 out of 255 and grew them back by up to four steps. Ten reference pieces contributed 8,681 interior nodes.

| Procedure | Total area (cm²) | Selected area (cm²) | Area-weighted median (cm²) | Eligible steps | Disputed steps |
|---|---:|---:|---:|---:|---:|
| Original | 7.97 | 7.05 | 1.96 | 18,797 | 769 |
| Cut on disagreement | 7.13 | 6.51 | 0.12 | 21,346 | 672 |
| Join only | 7.97 | 7.54 | 1.96 | 22,579 | 845 |
| Cut on disagreement and join | 7.13 | 6.59 | 0.24 | 22,170 | 734 |
| Cut on the gap field and join | 6.48 | 6.48 | 0.21 | 21,975 | 759 |

Selecting whole sheets in descending size order could overshoot the common target of 6.48 cm². The largest overshoot reached 1.06 cm². To separate variation in step eligibility from variation in disagreement, we restricted a further comparison to directed reference steps with exactly one matching sheet in every procedure. Nine pieces contributed 17,763 such steps. The two joined cuts disputed the same 578 steps. The gap-field cut disputed one additional step. Each of the other three procedures disputed 578 steps.

**Assignment of fault from the raw scan.** We sampled the same 84 CT blocks across the five procedures. The scan judge selected the correct continuation in 88.5% to 92.0% of 400 controls per procedure. Every disputed step was examined. The judge left 296 to 378 selected disputes per procedure unresolved. Within each category we assigned these disputes in the proportions observed among decidable cases. The first definition includes shifts and the second excludes them.

| Procedure | Selected, first | Selected, second | Common, first | Common, second |
|---|---:|---:|---:|---:|
| Original | 2.244 | 1.130 | 1.782 | 0.666 |
| Cut on disagreement | 1.732 | 0.556 | 1.778 | 0.576 |
| Join only | 2.170 | 1.049 | 1.778 | 0.663 |
| Cut on disagreement and join | 1.886 | 0.622 | 1.775 | 0.573 |
| Cut on the gap field and join | 1.958 | 0.785 | 1.769 | 0.616 |

Values are estimated changes attributed to the trace per 100 directed steps. Each selected column uses the procedure-specific denominator above. Both common columns use the same 17,763 steps. Under the second definition the difference between the two joined cuts narrowed from 0.164 to 0.044 changes per 100 steps on common support, calculated before rounding. Under the first definition the ordering reversed. Conditioning on survival excludes sites where cutting may have removed a switch. The seam falls below the later minimum step count, and its steps share reference pieces. These descriptive results cannot establish equivalence or replace the full four-scroll comparison.

**Second image check.** Of 387 original-trace departures classified as jumps, 186 on six reference pieces supported a complete strip on both proposed paths. The scan judge attributed 55 to the trace, 55 to the reference and left 76 unclear. A separate bidirectional image rule flagged the trace alone in 27 of the first 55 pairs and the reference alone in two. When the judge attributed fault to the reference, the image rule flagged the reference alone in seven pairs and the trace alone in nine. The same scan underlies both decisions. Their asymmetric agreement is a reason to retain blinded physical adjudication as an outstanding test.

### 4.9 Performance of the local acceptance rule on PHerc. 343P

The native condition yielded 606 eligible locations. Bad links accounted for 1.87% of evaluated links, exceeding the prespecified limit of 1.50%. The wrong-turn proportion of 0.49% stayed within its limit of 0.50%. Artificial closure left only 204 eligible locations. The low-acceptance subset pooled across conditions had 78. Both comparisons fell below the specified minimum of 230. The failure on native data rules out using this filter alone to certify a join. The result is recorded under R0977 in the companion study of dismissed methods.

## 5. Negative results and sources of error

- **A third trace**, its slabs shifted by 288 slices, made the joined sheets smaller on all 14 scrolls tried: by 18% on PHerc. 332 (940 to 770 cm²†) and by 4 to 44% on 13 more (30,539 to 24,544 cm² in all†). On PHerc. 1203 and one additional specimen (identifier omitted) the way of cutting changed too. The changes in 100 steps fell on five, rose on five and stayed on two†; one had no earlier count. PHerc. 1218 and 826 went over the limit (0.52 and 0.56†).
- **Larger joins.** Joining whole sheets to whole sheets failed its marks. On PHerc. MANB 8,753 of 34,302 known steps across the new seams were wrong.
- **A two-witness check for pressed stacks** cut wrong links from 3.42 to 0.83% on the flat fragment PHerc. 500P2, but only from 3.30 to 2.35% on the coil PHerc. 139†, against a mark of one half. The published turns of 139 contain slips [8, 18], so part of that miss may be the key's.

## 6. Limitations

1. **Two of four scrolls missed their marks.** None of the four was used to choose the cut. The fall in changes held on all of them, the gain in size on three. Where the trace is already good, as on 332, the cut breaks more than the join mends.
2. **Known pieces do not represent the roll.** The cut gives up 16 to 34% of the traced area but only 1 to 8% of the known surface covered before. So it falls more often where no known piece lies, and the rate there is unknown.
3. **The judge is a program.** Its controls are easier than real disputes, and on 1545 it was right on 85.3%, just above the floor. No person has ruled on a sample.
4. **Four scrolls, one scan each.** Both pictures share the scan's faults, and the ranges cover the choice of known pieces only.
5. **An average hides single faults.** Two joined sheets of 1451 change layer inside themselves, and one of 343 is probably numbered one turn wrong†.

## 7. Discussion

OneSheet reports that cutting 796 unchecked traces reduced the share of point pairs on different sheets from 8.1% to 1.2% while retaining 66% of the area [8]. ROSSAAT joins first and cuts where a winding model detects a jump, reporting a fall in error from 5.3% to 4.2% after discarding 41% of the area [9]. Different reference surfaces and error definitions preclude direct comparison with our step counts. Stevens drops contradictory patches before joining [7]. Watts cuts at inconsistent crossings and solves again [10]. The program layerslip moves displaced regions back onto the original sheet [18].

Like our method, sheetvote uses disagreement to locate cuts. It combines votes from repeated traces grown from random starts [21]. We compared two traces from different predictions of the same scan. For rejoining, fiberjoin combines fibre matching with CT evidence to join pieces across gaps or cuts [22]. Papyrus Ridge uses two rings of mesh points to propose a local repair and evaluates recovery of withheld vertices [23]. We did not benchmark these tools on our test pieces.

As in Li et al. [5], disagreement cannot reveal a switch shared by both inputs. Our four procedures isolate the effects of cutting and joining at matched area. Local sheet following has also been studied [19]. In a public test the organisers’ neural tracer often stopped before switching [20].

A later check on PHerc. 211 separated agreement within an existing patch from extension past its boundary. Two chart sets together lay within two voxels of 13,712 of 21,661 reference nodes. Of these, 5,717 matched both sets and 3,332 matched only the supplementary tracing. None of five candidate starts on the flanks passed the inward CT check. Improved correspondence inside the patch therefore supplied no verified extension across its edge.

A separate check of adjacent PHerc. 211 strips identified 194,061 repeated nodes of grade 2 or higher across 133 shared columns. The strongest local CT path returned to its starting boundary, yet only three of 18 probes passed all three profile checks. Exact agreement in duplicated coordinates does not establish continuity past the shared strip.

## 8. Conclusions

At matched retained area, cutting at disagreements reduced the estimated rate of sheet changes on all four scrolls. Rejoining increased sheet size relative to cutting alone, but the combined procedure met both criteria on only two of the three designated test scrolls. The estimates apply to surfaces sampled by the available reference patches. A blinded human assessment of disputed steps would test the reliability of the automated judge on the cases that determine the reported reduction.

## 9. Contributions and acknowledgements

Artificial intelligence agents under the direction of the project lead designed, ran and wrote up the tests (with one team carrying out the primary analyses and a second team producing the shifted third trace). HerculeX is by Adam Betka (MIT). Scans, m7 predictions, gap fields and published surfaces come from the Vesuvius Challenge and its partners (**CC BY-NC 4.0**, with mandatory citation of **EduceLab-Scrolls**, Parsons et al. 2023, `arXiv:2304.02084` [24]). The m7 network is by the first-place team of the organisers' contest. ATLAS-30K is by Qualzz20 (MIT), the public sheet sets by broekzak (CC BY-NC 4.0).

## 10. Data and code availability

**Public code and datasets:**
- Cut-and-rejoin surface geometry utilities and code: [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin).
- Public changelog, companion preprints, and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- External public tools and datasets used in the study: HerculeX [12] (commit `d1d5c6cf`), ATLAS-30K [13], the 13 public HerculeX whole-scroll sheet sets [14], and underlying CT scans, `m7` surface predictions, and gap fields from the Vesuvius Challenge Open Data collection (**CC BY-NC 4.0**).

**Archive completeness, exclusions, and scope:** Primary traces matching recorded sizes and SHA-256 digests exist for all 37 slab windows. Twelve secondary traces matched the historical manifest: all five slabs each of `PHerc. 1451` and `PHerc. 332`, two of 22 slabs of `PHerc. 1299`, and none of the five slabs of `PHerc. 1545`. For the remaining 25 windows, 20 later trace files and five archives labelled as containing the second trace and cut were located; across seven windows present in both collections, every alternative file differed in recorded size and digest even after decompression, so compression alone does not account for the discrepancy. The available records do not establish which versions supplied the remaining 25 windows in the original comparison, and the original per-step tables were unavailable for all four scrolls, preventing a full historical replay. Intermediate run records, replay scripts, protected locations, and internal repository files are retained offline rather than redistributed here. One embargoed local-follower subsection from the internal draft (`Section 4.8` and its table) and two restricted collection identifiers have been omitted pending organizer publication clearance through 25 June 2027. Sharing joined sheets is subject to **CC BY-NC 4.0** and future release decisions.

**Data attribution & license:** Scroll-derived data and measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [24].

## References

1. W. B. Seales, C. S. Parker, M. Segal, E. Tov, P. Shor, Y. Porath. 2016. From damage to discovery via virtual unwrapping: Reading the scroll from En-Gedi. Science Advances 2(9), e1601247. https://doi.org/10.1126/sciadv.1601247
2. G. Angelotti, S. Parsons, F. Nicolardi, Y. Nader, S. Johnson, D. Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085. https://arxiv.org/abs/2606.29085
3. Vesuvius Challenge. 2026. Open Problems: Why Reading Every Herculaneum Scroll Is Still a Challenge. scrollprize.org. https://scrollprize.org/2026_open_problems
4. M. Januszewski, J. Kornfeld, P. H. Li, A. Pope, T. Blakely, L. Lindsey et al. 2018. High-precision automated reconstruction of neurons with flood-filling networks. Nature Methods 15, 605-610. https://doi.org/10.1038/s41592-018-0049-4
5. P. H. Li, L. F. Lindsey, M. Januszewski, Z. Zheng, A. S. Bates, I. Taisz et al. 2019. Automated Reconstruction of a Serial-Section EM Drosophila Brain with Flood-Filling Networks and Local Realignment. bioRxiv 605634. https://doi.org/10.1101/605634
6. S. Wolf, A. Bailoni, C. Pape, N. Rahaman, A. Kreshuk, U. Koethe, F. A. Hamprecht. 2019. The Mutex Watershed and its Objective: Efficient, Parameter-Free Graph Partitioning. IEEE TPAMI; arXiv:1904.12654. https://arxiv.org/abs/1904.12654
7. W. Stevens. 2024. scrollreading: code and experiments related to reading the Herculaneum Papyri. Software, GitHub. https://github.com/WillStevens/scrollreading
8. Pray Apostel (praysimanjuntak). 2026. OneSheet. Software, GitHub. https://github.com/praysimanjuntak/onesheet
9. ROSSAAT. 2026. Traced papyrus sheets in 26 Herculaneum scrolls. Data set, Hugging Face. https://huggingface.co/datasets/ROSSAAT/herculaneum-traced-sheets
10. M. Watts. 2026. lattice-unroll: one surface per papyrus sheet, solved exactly from the public spiral-tracks data. Software, GitHub. https://github.com/mrwatts88/lattice-unroll
11. J. C. Knight, N. G. Leveson. 1986. An experimental evaluation of the assumption of independence in multiversion programming. IEEE Transactions on Software Engineering SE-12(1), 96-109. https://ieeexplore.ieee.org/document/6312924/
12. A. Betka. 2026. HerculeX: virtual unwrapping of Herculaneum scrolls from X-ray CT. Software, GitHub. https://github.com/adambetka2/HerculeX
13. Qualzz20. 2026. ATLAS-30K. Data set, Hugging Face. https://huggingface.co/datasets/Qualzz20/ATLAS-30K
14. broekzak. 2026. HerculeX whole-scroll sheets (m7). Data set, Hugging Face. https://huggingface.co/datasets/broekzak/herculex_sheets
15. Vesuvius Challenge. 2025. Scanning Herculaneum Scrolls at Scale. scrollprize.substack.com, 25 April 2025. https://scrollprize.substack.com/p/scanning-herculaneum-scrolls-at-scale
16. spencerdavis-tx. 2026. Scroll 3 (PHerc0332) m7 surface predictions: ~70% of positive voxels are phantoms where the masked CT is 0. GitHub issue ScrollPrize/villa 1114. https://github.com/ScrollPrize/villa/issues/1114
17. TAUIL-Abd-Elilah. 2026. Surface predictions include sheet outside the CT support - intended? GitHub issue ScrollPrize/villa 1254. https://github.com/ScrollPrize/villa/issues/1254
18. cwklurks. 2026. layerslip: find sheet switches in a traced surface and undo them. Software, GitHub. https://github.com/cwklurks/layerslip
19. N. Klenert, V. Lepper, D. Baum. 2023. A Local Iterative Approach for the Extraction of 2D Manifolds from Strongly Curved and Folded Thin-Layer Structures. IEEE TVCG; arXiv:2308.07070. https://doi.org/10.1109/tvcg.2023.3327403
20. D. Solanke. 2026. sheet-tracer-eval: how far the public sheet tracer gets on held-out PHerc0139. Software, GitHub. https://github.com/damsolanke/sheet-tracer-eval
21. samvsnvsn. 2026. sheetvote. Software, GitHub. https://github.com/samvsnvsn/sheetvote
22. Rotem Ashkenazi. 2026. fiberjoin. Software, GitHub. https://github.com/rotem4997/fiberjoin
23. Waleed (waleed2247). 2026. Papyrus Ridge. Software, GitHub. https://github.com/waleed2247/papyrus-ridge-tracer
24. S. Parsons, C. S. Parker, C. Chapman, M. Hayashida, W. B. Seales. 2023. EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
