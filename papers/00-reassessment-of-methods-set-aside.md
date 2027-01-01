# Reassessment of 1,109 methods set aside in a program for virtual unrolling and ink detection

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/00-reassessment-of-methods-set-aside.tex) · [PDF](pdf/00-reassessment-of-methods-set-aside.pdf)*

## Abstract

A method set aside after an experiment may have failed its intended task, a narrower test or a test that could not answer the question. We audited 1,109 approaches set aside in one program for virtual unrolling and ink detection in carbonized Herculaneum papyri between August and December 2026. Artificial intelligence assistants classified each decision, graded its evidence and traced later changes in code, results and project decisions. Of 540 entries classified as tested failures, 97 had strong negative evidence. At the 28 December cutoff, 250 entries lacked a verdict. Later records reversed 94 dismissals in whole or in part and required corrections to 183 others without reversing their verdicts. We retained those counts and conducted follow-up experiments. On 22 blocks of PHerc. 343P the bad-link rate of 1.87% exceeded a registered ceiling of 1.50%. A search for sheet switches found 18 of 213 events. Among 90 events that fit the diagnostic window, it found 13, whereas the same detector flagged 81 when given the crossing locations. An ink detector placed 76.75% of its points within transplanted stroke outlines and 77.15% within identical outlines filled with apparently bare tissue. Both results show how a test can supply information that the method must discover in use. The register represents one research program and cannot estimate the field’s overall success rate.

**Keywords** · virtual unrolling, Herculaneum papyri, negative results, reproducibility, validation

> **Public Preprint Scope Note:** Of the `1,109` historical approaches in the internal register, **`946` entries rest exclusively on publication-cleared material** (`458` tested & failed, `171` replaced, `112` never properly tested, `101` stopped for lack of runs/data, `61` worked in setup & did not transfer, `29` rule changed after seeing numbers, `14` too slow/costly; current status: `612` stands, `156` wording corrected, `99` no record of use found, `60` partly reversed, `10` open, `9` no longer rejected). **`163` entries touching an embargoed specimen have had all specimen-specific measurements, table rows, and cube analyses omitted from this public preprint pending organizer publication clearance through 25 June 2027.** Aggregate counts in Tables 1–2, Table 10, and Section 4 headings retain the full `1,109`-entry denominator from the 28 December cutoff.

## 1. Introduction

Herculaneum scrolls are read by scanning them with X-rays, tracing each papyrus sheet through the scan, flattening it, and running a network that marks likely ink. One roll, PHerc. 1667, has been unrolled and read as a whole [1]. The organisers of the Vesuvius Challenge list the open problems: sheets that merge, traces that change sheet, tightly pressed regions, and ink networks that work on one scroll and not on another [2].

Failures are rarely written up. In one set of social science experiments, null results were 60 points less likely to be written up than strong ones [3], and the same loss has been argued for machine learning [4]. That has a price: others repeat the attempt, or take silence for a gap worth filling. There is a second danger. A small test that found nothing is often quoted as if it had shown that nothing is there [5]. A list of failures is useful only if it says how strong each one is.

We examined why approaches were set aside in one virtual-unrolling program, how strong the evidence was for each decision, and whether later records changed it. The register includes tested failures, superseded methods and proposals that lacked a fair test. These distinctions determine which cases can support a methodological inference. We know of no comparable register for this field, although we did not conduct a systematic search.

## 2. Research material and eligibility

**The program.** Artificial intelligence (AI) agents proposed, ran and reviewed the experiments. One person, called the owner below, set the direction and took the main decisions. Records run from August to December 2026: 252 of the 1,109 entries date from August, 82 from September, 4 from October, 47 from November and 724 from December. Several groups of agents worked at the same time and did not always know of each other. That matters for section 5.

**Scans.** Public X-ray volumes of the Vesuvius Challenge and EduceLab, from 1.1 to 9.6 micrometres a voxel (a voxel is a 3D pixel), of more than thirty scrolls and several opened fragments. Some early tests used copies shrunk to as much as 276 micrometres. Some used a modern roll carbonized for tests by the US National Institute of Standards and Technology (NIST), and many of the first ones used scrolls made up by a computer, called simulated scrolls here.

**Words used.** A *turn* is one winding of the roll. A *trace* is the surface a program follows through the scan. An *ink map* is the picture an *ink network* draws of where it expects ink. A *letter classifier* names the letter in a piece of ink map. *Overlap* is the Dice score, where 1 is perfect. A *cutoff* is the value above which a point counts as ink. A *cube* is a small block cut from a scan. *PHerc.* and a number is the catalogue name of a Herculaneum papyrus. The *back* of a sheet is the side where no writing is known, so marks there are counted as false, though ink may show through.

**Answer keys.** These differ in quality, and every result below depends on which one was used:

- hand-traced or published turn numbers on a few scrolls;
- ink outlined on infrared photographs of opened pieces;
- the published text of PHerc. 172 and PHerc. 343;
- the ink map of a sharper scan, which is itself a network's output. Tests on PHerc. 841 and 814 mostly rest on this one.

Specimen-specific measurements subject to pre-publication embargoes through 25 June 2027 are omitted from this public preprint.

**What counts as a dismissed approach.** Anything the program tried, planned or considered and then gave up, turned down, replaced or left without a verdict. We keep seven kinds apart (Table 1).

| Area | Failed | Did not transfer | Too slow or costly | No runs or data | Replaced | Rule changed after seeing the numbers | Never properly tested | All |
|---|---|---|---|---|---|---|---|---|
| Ink detection | 159 | 20 | 0 | 33 | 15 | 1 | 23 | 251 |
| Sheet tracing and joining | 146 | 29 | 0 | 30 | 23 | 7 | 36 | 271 |
| Reading and language | 88 | 11 | 0 | 18 | 31 | 5 | 4 | 157 |
| Transfer between scans and scrolls | 15 | 7 | 0 | 10 | 2 | 1 | 14 | 49 |
| Imaging and simulation | 27 | 1 | 0 | 11 | 4 | 1 | 17 | 61 |
| Speed and cost | 50 | 8 | 10 | 7 | 22 | 3 | 18 | 118 |
| Process | 55 | 2 | 4 | 17 | 94 | 15 | 15 | 202 |
| **All** | 540 | 78 | 14 | 126 | 191 | 33 | 127 | 1,109 |

**Table 1.** Dismissed approaches by area and kind. Ten of them are no longer rejected (section 5).

## 3. Register construction and evidence assessment

**Building the list.** Twelve AI assistants went through all 136 issues, 473 pull requests, result folders, rulings and notes, and three more looked for what the first twelve had missed. They wrote 1,344 draft entries. Merging repeats three times left 1,071. One result of 28 December came on top, and 37 approaches from 93 more pages that another assistant pointed out (see below), which makes 1,109.

**Checking the numbers.** A second assistant sought the source of the main numerical claims in each entry. Of 1,109 entries, 591 matched a machine record, 463 matched a written report only, one combined machine records and written reports, 44 contained no number to check, nine had conflicting records and one source was not opened. The register says which is which. In a few of the 591 one printed figure stands in a written report only (R0018 is quoted below; R0637 is omitted with the embargoed subset). In 293 entries no pass mark had been set, 96 of them among the 540 that failed. There "failed" means that the result went against the idea, not that it missed a pass mark.

**Grading the strength.** *Strong*: a large or repeated test on real data, or a proof by construction, with controls that behaved, where a useful effect would have shown. *Moderate*: a fair test with limits. *Weak*: few units, no positive control, one training run, simulated data only (unless the claim is about the simulation or the arithmetic itself), or a faulty instrument. *None*: not tested, or void.

**How steady are the grades?** A second assistant graded 50 entries, drawn by lot before the last additions, without seeing the first grades. Both gave the same kind to 33 of 50 (kappa .43, where 0 is chance and 1 is full agreement), the same status to 39 (.54) and the same strength to 37 (.63). They agreed far better on the coarse questions: 46 of 50 on whether an entry has a verdict at all, 48 of 50 on whether it was later reversed, and 47 of 50 on strength to within one step. "Replaced by something better" was the least steady kind: none of six was confirmed. The first assistant called 27 of the 50 a plain failure, the second 35. So the counts by kind are approximate, the 540 above all, and a single grade should be read together with its row.

**Looking for what came later.** This step was added on 27 December, at the owner's request, because notes in the repository were often not updated when a later agent changed the verdict. The rule was that a note alone is no proof that a dismissal still holds.

- *Where:* the three newest versions of every file on all 1,727 branches (95,094 file versions), 2,211 issue and pull request texts with their comments, 24,718 commit messages, the names of 29,269 files in the shared drive, and that day's working folder. State: 27 December 2026, 23:36 UTC.
- *How:* for nearly every entry, two or more differently worded searches after the date of the dismissal, by the words of the idea and by its names in code (for some the register records only one). For "never run" and "not used" no start date was set, and every group of agents was searched. Code and run records decided, not notes. Promising hits were opened.
- *Second search:* 255 entries of minor weight had at first been judged from the list of search hits, without opening the files. They were searched again with other words, the hits were opened, and 44 of the 255 changed (17%). After merging, 235 of them are left in the register. Reuse often hid under another name: a method borrowed from finding geological faults lived on, as a measure called semblance, inside a program that follows sheets.
- *What the search misses:* other tasks in the same program had found reversals on their own. We listed 52 of them before opening our register. Five were newer than our search. Of the other 47, the register had caught 38 (81%, 95% range 67 to 90). The eight real misses have been put right and one did not belong in the list. Those tasks had seen part of our draft list, so the check is not fully blind. Without the two sources that our rows cite themselves it is 24 of 31 (77%). In five of the 38 the change stood only in a neighbouring entry; counted in the entry's own row it is 33 of 47 (70%). If that rate holds, some tens of the entries marked as standing need a change that we have not found.
- *Asking a second reader:* another assistant had read the project's commits, its issues and the newer files on the shared drive for a different task. We sent it the 108 entries for which we had found no run and no use. It knew of a run or a use for four of them and of something close by for twelve. For the other 92 it had seen nothing either. It also named 93 pages with a list of dropped approaches that our files had not cited. We read all of them. Most of what they drop was in the register already; 36 entries were new, one more came from the assistant's own list of reversals, and 19 needed a correction.
- *Words used:* where nothing turned up we write "no record of use found". Where the search could not settle the matter, the entry is open and not rejected.

| Status on 28 December 2026 | Entries | Meaning |
|---|---|---|
| Stands | 714 | Later records were searched and none changes the verdict |
| Stands, wording corrected | 183 | The verdict holds; a number, reason, scope or kind was wrong |
| Partly reversed | 84 | Holds for some data or versions, reversed for others |
| No longer rejected | 10 | Adopted, accepted or passed later |
| Open | 11 | A run is under way, records conflict, or a decision is missing |
| No record of use found | 107 | No test and no use found in the records |

**Table 2.** What the search after the dismissal found. The 183 corrections mix faults of the old records with slips of our own first draft; the register does not separate them. Many dismissals were recent: 524 of the 1,109 were dismissed on 20 December or later, and 360 of the 714 that stand. For these there was little later work that could have changed the verdict.

In the text and tables, ° marks an entry that is reversed in part or no longer rejected.

**Left out on purpose.** No proposed Greek reading and no place on any protected scroll is given. Nothing measured on PHerc. 1447, which the program keeps aside, appears, nor any score on the 12 cubes set aside for a final test. Where a pooled figure would have revealed them, we recomputed it without them or left it out.

The register, historical decisions and denominators in Tables 1–10 were fixed on 28 December 2026. Subsequent findings are reported separately from those classifications. The follow-up comparisons reported below through 31 December used different samples, controls or outcomes. We inspected the later reports for their bearing on the original decisions and retained the historical sampling frame.

**Recovery and reanalysis.** We compared archive inventories with the file names and checksums in the original records. We checked recovered geometry against registered coordinates or archived area summaries, as appropriate to each experiment. For network outputs we checked that the original counting procedure reproduced the recorded totals before changing the analysis. When a match could be verified for only part of a collection, we reported the size and selection of that subset. These comparisons use earlier material and do not constitute independent replication.

## 4. Results by methodological issue

The entries are sorted here by lesson, not by area as in Table 1. The ten lessons cover 925 entries. The other 184 were set aside with little or no test; most of them come back in section 6. The examples are the clearest ones we found, so they are stronger than the average entry. Numbers in brackets such as (R0010) point to the register.

### 4.1 The score failed before the method did

*165 entries: 43 strong, 80 moderate, 35 weak, 7 without evidence.*

**Overlap scores do not see the worst error.** Swapping two sheets left the score unchanged. When less than about a quarter of the sheet had been found, thickening a faulty outline raised the score by up to .097 (R0010).

**Some scores rose with the error.** On a simulated scroll a surface score went from .978 to .990 as the surface was pushed two voxels off the sheet (R0018). An ink score that needs no traced sheet ranked "ink" above bare papyrus in 67 to 85% of pairs in simulated cubes with no ink at all, where chance gives 50% (R0006). Likeness to real handwriting improved on three of three fragments when the true outlines were damaged (R0004).

**A control for added pixels.** We varied recall, noise and merge shape across 132 settings for each of two simulated geometries, averaging over 24 cases per setting. The host’s public surface scorer at its defaults rewarded a full merge in 99 settings for separate sheets and 106 for spirals. With only false pixels added, the counts were 71 and 82. After we first restored the missing papyrus pixels, adding the same false pixels improved the mean score in neither geometry at any setting. Our independent implementation of the published formula gave different counts for the last comparison, 29 and three. Both calculations used single slices.

**People and AI viewers have to be tested too.** Asked whether 12 traced lines stayed on their sheet, one person said yes to all 12, and six had been made wrong on purpose. A second answer sheet of that trial has 7 yes, 4 blank and 1 "can't tell" (R0029). AI viewers caught every planted error, yet 20 of their 40 verdicts changed when the same places were shown again with more viewers and larger pictures (R0030).

**A chance model can be wrong too.** A test for rows of writing compared each map with shuffled copies that held less ink than the map. On one scroll 21 of 25 backs passed it, about as many as written sides. After the repair one of 25 did (R0085).

**One run is not a verdict.** One test for lines of writing, run on two sets of maps of the same 77 sheets, picked 6 and 10 sheets, with one in common (R0025). On 28 December the six sheets that the first hunt had put forward were counted again, with fifteen times as many random layouts. On the same maps three passed the stricter mark and three did not. On a second drawing of the same scan one of those three failed too, so two of six hold. Both the number of random layouts and the choice of map affected the result. Of ten letters that had passed the letter rule, four failed each time nearly the same patch was drawn again, and two passed once and failed once (R0261).

**Calibration on backs.** In a separate evaluation of 706 presumed blank backs, a test that relocated letter-sized clusters reported regular lines on 30 (4.2%) at a nominal 1% level. A second test, `vesuvius-ruled`, permutes row means. We recovered the maps of both faces from both readers at the central depth for five of the 43 PHerc. 1585p backs in this collection. Reconstructed angles agreed to the recorded 0.1° and areas to within 0.06 cm². One standardized score exceeded the software’s strong-signal threshold of 8. The five charts were selected by availability and cannot determine its false-alarm rate.

**A weak instrument finds nothing and proves nothing.** 541 pieces of fourteen unread scrolls showed "no letters". On the ink maps behind that verdict a letter classifier could name 13 of 44 letters known to be there, against 37 of 44 on a newer network's maps. On the eight of these letters that the newer network had not been trained on it was 2 against 7. The verdict was void (R0008).

*Others.* The public contest on surface detection warns that Dice can look good on merged sheets [6], and layers of folded papyrus were joined by a network trained on it [7]. Reusing a test set can overfit it [8], and so can choosing models by a noisy score [9], though a study of over 100 contests found little harm from reusing the test set [10]. Simulated X-ray images have matched real training data in surgery [11]. So the lesson is not that simulation never works, but that ours were too easy.

### 4.2 Sheet identity at contacts and across gaps

*81 entries: 17 strong, 34 moderate, 28 weak, 2 without evidence.*

| Cue or check | Result | Compared with | Entry |
|---|---|---|---|
| Sheet direction measured at one point | chose the right one of two continuations at 23 of 36 and 13 of 27 places on two new fragments | plain distance: 24 and 14 | R0171° |
| Order of the layers around a sheet | accepted 22 of 78 whole turns known to be right; caught 36 of 47 joined on purpose from two different turns | 59 of 78 asked | R0162 |
| Numbering every sheet in a box | accepted 18 of 78 of the same turns; caught 28 of the same 47 | 59 of 78 asked | R0028 |
| Public network and tracer on tight stacks | 3.1, 6.2 and 7.1% of places accepted by the program's own second check | 30% asked | R0174 |

**Table 3.** Cues and checks at places where two sheets touch or run side by side. "Asked" is the pass mark set before the test, here and in Table 4.

Several cues carry some information. None was good enough to decide alone. Summed over blocks of the surface instead of read at one point, sheet direction even became the default way to follow a sheet (R0171°). Once two sheets have run together in the map of papyrus, no clean-up we tried parted them.

The best automatic follower we have is better than the old one and still not safe. As it is really used, on short pieces that are kept only if they match a sheet already traced, 73 to 80% of the pieces kept lay on the right turn. The sheet they were matched to was itself right at 63 to 78% of those places. The archived register had no scores for the public tracer VC3D in this comparison at the time of its review.

**Two traces from different images of the same scan.** Cutting at disagreements and rejoining the pieces reduced estimated sheet switches by 46–73% at matched area on four scrolls, using the amended measure in section 7. The combined procedure retained 16–34% less area than the original. It was required to halve switch frequency and increase the area-weighted median sheet size at least 1.5-fold on each of three designated scrolls. PHerc. 1299 and 1451 passed both criteria. PHerc. 1545 missed the size target, and the additional scroll, PHerc. 332, missed both. The procedure was adopted despite missing the full criterion (R0535).

**Replaying the PHerc. 332 geometry.** We verified both input traces for all five slabs. Reconstructing the uncut and cut surfaces reproduced the archived sheet counts, total areas, area-weighted medians and maximum areas at the reported precision. Before rejoining, the cut reduced the total area from 706.9 to 596.2 cm². A single boundary selected for reference coverage allowed a further comparison. Among 17,763 directed steps with a unique match in each of five procedures, the two-trace cut followed by rejoining disagreed with the reference at 578 steps. Cutting on the gap field alone and then rejoining disagreed at those 578 and one more. Restricting the comparison to common steps excludes places lost through cutting. Without physical adjudication these disagreements cannot establish the switch rate.

**Positive and negative trajectories.** A later application of the detector in R0173 to PHerc. MANBp flagged all five supported strips from trajectories classified as changing sheets. Four others lacked complete support. Only three switched strips from two starts could be paired with a trajectory judged to stay on its sheet. The detector also flagged two of those three controls. The positive result alone would have obscured the weak discrimination in this small paired sample.

**Finding the crossing.** We evaluated a search on SwitchBench-natural [48]. Geometry selected at most one location per patch, yielding 195 locations within the permitted area. Even if all had passed the image test, they could have reached only 38 of 213 reference events within 1 mm. The detector retained 84 locations and found 18 events (8.5%, 95% interval over patches 5.0–12.3%).

Ninety events fit a short strip centred on the reference transition. Among these same events the search and image test found 13, whereas the detector flagged 81 when supplied with the transition location. It also flagged four of 54 midpoints on switch-free runs. The high response at supplied locations measures recognition under favourable placement. Missing the right location accounted for much of the failure in the search.

*Others.* The winners of the surface contest report no effective solution for touching sheets [12], while the second-placed team parted some by raising a threshold [13]. A method that divides an image along its weakest links, guided by the expected shape, parted many joined layers in parchment rolls, though not all [14].

**Follow-up on seam detection.** On the original PHerc. 1451 pilot, the middle 32 measured positions were withheld on 4,478 mesh lines. Reviewing the highest-risk 5% identified none of 17 errors above two voxels with the combined detector and all 17 with the adapted HerculeX validity detector. In a different comparison pooling three panels, withholding eight positions at a sampling step of four gave a standalone failure detector 50 of 134 errors, versus 27 for the validity detector at the same proportional budget. Width, sampling step and roster changed together. Neither test establishes physical switches.

### 4.3 Dependence between sources of agreement

*58 entries: 12 strong, 26 moderate, 15 weak, 5 without evidence.*

| Who agrees | How often | What it was worth | Entry |
|---|---|---|---|
| Two training runs of one network that numbers turns | 471 points wrong in both, of 3,522 | 466 with the same wrong number; about 75 shared errors expected by chance | R0262° |
| Three simple traces of one surface picture | flagged 14.8% of 5,266 places where the trace steps onto a wrong sheet | 50% asked | R0263 |
| Five networks used as teachers | wrong together on 3,604 points | 3,482 of these were blank points called ink | R0249 |
| A sharp scan confirming marks of a coarse one | 78 of 111 marks | 33 of 51 on a back where no writing is known | R0250 |
| Two published scan files of one scroll | correlation .998 | one scan, exported twice | R0248 |
| Two AI viewers on proposed letters | 95 of 98 places | both name the proposed letter on 13 | R0257 |
| AI viewers meant to know nothing | their agreement was withdrawn in at least five letter searches | each had loaded the project notes, answers included | R0253 |

**Table 4.** What agreement was worth.

Disagreement is still useful as a place to cut, as section 4.2 shows, when the two traces come from different pictures. Where two training runs of one network were both wrong, they differed at only 5 of 471 points (R0262°), so sending people to the disagreements would have found almost none of those errors.

A second pair of winding models trained under the published WC21 setting gave a similar result on the 3,522 hand-labelled points of PHerc. 332. Of 517 shared errors, 511 assigned the same incorrect turn. We also checked two different traces across five complete slabs. Both came within ten voxels of 1,545 held-out points, yet no point had a validated turn assignment from both traces. Turn calibration therefore left no paired test of shared errors for those traces.

**Dependence on the selected surface.** For R0250 the sharp model accepted 33 of 51 selected marks on the back of PHerc. 841, compared with four of 60 random locations on that back. Reading the 51 marks from the opposite face gave 12 acceptances. Eight marks passed from both sides. The paired difference of 41.2 percentage points had a 95% interval of 18.0 to 61.8 when we resampled 37 occupied spatial blocks. Omitting the one surface responsible for 27 of the 33 back acceptances changed the difference to −5.9 points. The interval describes the observed surfaces and cannot represent uncertainty about other sheets. On the same back marks Hecate accepted 15 of 51, all among the original 33. The original model’s excess was 35.3 percentage points (paired 95% block interval 23.9–47.9). Dependence on the chosen model adds to the uncertainty about the surface.

*Others.* Independently written programs fail together more often than chance [15], and networks of different design share errors [16]. Disagreement between two runs can predict the test error on data like the training data [17]. On ours it did not: the two runs differed at about 3% of points and each was wrong at 14 to 15%. On scroll turn counts, one public tool reports a self-consistency of .670 beside an agreement with truth of .050 [18].

**Follow-up on chart separation.** A geometry model reduced root-mean-square error from 0.9290 to 0.8510 scanner voxels on one previously studied PHerc. 1299 component. Three gap settings regressed. A later audit of the PHerc. 1451 training data expanded each published chart bound by 15 voxels and grouped charts connected by shared scanner blocks. The nine original training rasters had no direct block in common with the pilot rasters, but all nine reached a pilot through other charts. Both fitted models were consequently retained for retrospective use only. The conservative footprints can include empty space and do not establish exposure to the external PHerc. 1299 evaluation.

**Proximity of repeated traces.** For R0256 and R0294, the relevant question is how much of the original sample changed. The 14 archived geometry bundles initially differed from their historical checksums. Restoring the old packaging reproduced all 14 digests without changing the surface arrays. For 24 permitted round-two centres, the median absolute offset along the recut surface normal was 0.66 voxels. Eight original grids on six scrolls allowed comparison across 12 regions, including a recovered grid on PHerc. 332. We obtained paired measurements at 33,163 of 33,676 points. The median absolute displacement along the local normal was below one voxel in 11 regions. Regional medians ranged from 0.12 to 1.06 voxels. Availability determined inclusion, and six regions came from PHerc. 343. A second tracing can therefore repeat a feature of the original sample even if both tracings are technically valid.

### 4.4 Ink-like responses on blank papyrus

*80 entries: 6 strong, 39 moderate, 33 weak, 2 without evidence.*

| Sign | On ink or the written side | Where no writing is known | Entry |
|---|---|---|---|
| Mark fades with depth | 191 of 261 known strokes (73%) | 35 of 51 false marks (69%) | R0310 |
| Two networks on a sharp scan, PHerc. 332 | 106 and 83 of 120 marks | 101 and 57 of 120 on the back | R0007 |
| Thin bright layer at the written surface | 3.1 grey levels brighter (interval .9 to 5.2) | 3.9 at 14 false marks (interval .2 to 7.5) | R0309 |
| Bright grains near the surface, 20 crops | 63 grains under ink | 62 grains under bare papyrus | R0323 |
| Broken-up surface | ranks marked places above others in 72% of pairs | 72% under false marks | R0345 |

**Table 5.** Physical signs of ink, on ink and where no writing is known. Some of the marks on backs may be ink showing through.

Two results keep this from being a plain "no". Just inside the written face, the raw scan is brighter under known writing on several scrolls, though false marks can be bright too, and at the surface itself brightness did no better than luck (R0306). Surface roughness was not seen on three other scrolls, where the test was weak, nor on photographed ink of PHerc. 500P2. There the sign was the opposite, -.60 grey levels (95% range -.97 to -.23), with a placement of the outlines chosen after a first run had given -.22 (-.57 to .14) (R0308, R0063). A sign can be real on one scroll and useless as a rule.

**Simulated ink misled us.** A network raised the share of faint simulated strokes found in real scans from 139 to 386 of 584. On photographed ink of three papyri its points fell on ink no more often than chance (R0307). A second network, trained on simulated strokes as wide and as weak as real ones, did not help either: its points fell on photographed ink only .5 points more often than chance (95% range -1.0 to +2.0) (R0329).

**What the detector learned from a transplant.** Using Kundu’s method [49], we copied voxel columns from PHerc. 500P2 into images from other papyri. We kept the location and outline fixed and changed the donor tissue. Across three held-out papyri and two seeds, a detector trained on transplants placed 76.75% of its points within outlines filled with annotated ink and 77.15% within the same outlines filled with apparently bare tissue. The paired difference was −0.40 percentage points (95% block interval −1.49 to 0.66). On untouched images, 21.64% fell inside those outlines and 16.95% on photographed ink. The transplant procedure itself supplied a strong cue. Recovery of the inserted shape alone could therefore give a misleading account of ink sensitivity.

**Plain pictures, AI viewers.** On 28 December pictures that combine a band of layers and remove the slow background did better on PHerc. 172: letters known for certain were named first in 17% of looks and were among five answers in 41%, above chance. On PHerc. 343 the same check did no better than luck, even on published letters. An earlier dismissal of untouched raw-slice views is therefore partly reversed on band-filtered views.

**Orientation and coverage.** On the original meshes of 200 registered pieces from PHerc. 814 and 841, a fibre-orientation measure gave a clear assignment at all three placements of the trace in 103 pieces. All 103 retained their direction. A gap-based measure was clear at all three placements in 36 pieces, of which ten retained their direction. This comparison tests stability under displacement. The written face still requires an independent reference.

*Others.* Carbon ink was invisible or barely visible in phantoms of uncarbonized papyrus at 38 and 100 micrometres [19], and in a plain X-ray image of a carbonized model roll, for ink without lead [20]. Height maps of 14 samples show no general relief cue, yet a network trained on the same maps reached .89 overlap at .34 micrometres and about .5 at 2 micrometres and coarser [21]. Surface shape carried ink in a phantom and one fragment [22], and texture on 25 letters of PHerc. 172 [23], the first letters were found through a crackle pattern seen by eye [24], and lead was found by X-ray fluorescence [25]. The fair summary is that no single sign we tried works in general at the resolution of our scans.

### 4.5 Transfer across specimens, scans and simulations

*64 entries: 9 strong, 37 moderate, 17 weak, 1 without evidence.*

| Method | Where it was set up | Elsewhere | Entry |
|---|---|---|---|
| Detector of places where a line passes from one sheet to the next, average precision | .657 and .749 on the simulator it was trained on | .127 and .156 on the other simulator; chance about .05 | R0397 |
| Following the fibre branch along the axis | 4 of 4 forks right on PHerc. 172 | 0 of 4 forks right on PHerc. 332 | R0417 |
| Uncertainty score that says where to look | 57% of errors in 12% of the area, simulated | 9 to 10% on four of five real crops | R0392 |

**Table 6.** The same method where it was set up and elsewhere. The two columns do not always count the same thing, so the labels say what is counted.

**Matching the orientations in R0389.** The 171 calls to asymmetric capitals on reflected maps by the adapted reader R17 combined upright and 180° views. The 18 calls by the reference reader B2 used upright maps alone. After a reflection and a 180° rotation, five of the nine asymmetric classes can resemble their originals. A reflected call in that view need not be a spurious detection.

We counted each size separately on three PHerc. 841 surfaces, using a 30-pixel exclusion radius within size. At R17’s original cutoff of 0.492, the upright counts were 119 original and 71 reflected. The turned counts were 103 and 100, reproducing the earlier totals of 222 and 171. At the same 0.50 cutoff and upright orientation, B2 produced 79 and 18, R17 produced 113 and 69, and R20 produced 61 and 27. The excess of original calls divided by the square root of all calls was 6.19, 3.26 and 3.62, respectively. Correcting the comparison narrowed the difference. Neither adapted reader exceeded B2 on this measure, and the same numerical threshold need not imply the same false-alarm rate.

A separate paired reanalysis used 141 reference letters on five fragments from three papyri. We used training fold 3 for all three readers. On V5 maps, B2, R17 and R20 correctly classified 67, 62 and 58 letters. On V3 maps the corresponding counts were 40, 38 and 41. R20’s one-letter advantage over B2 on V3 combined ten gains with nine losses. The comparison reused these fragments and does not measure performance on a new population of manuscripts.

The cutoff that leaves 1% false ink on a sheet's own back ranged from .39 to .71 over 25 scrolls, with .81 on PHerc. 172, and varied as much between maps of one scroll as between scrolls (R0401).

*Others.* Leaving one papyrus out cost much in published work as well: overlap .76, .82 and .48 on three [21]. With equal tuning, no method for new domains beat plain training [26]. Yet a detector trained on three fragments found the first traces of ink on two unseen rolls [1]. Transfer happens. It has to be shown each time.

**Follow-up on synthetic training.** On one PHerc. 139 development field with 20 marked positive and 241 explicitly negative vertices, mixed synthetic and real training yielded average precision of 0.6390 on the first run and 0.3523 on the repeat. The intensity baseline scored 0.5193 both times. The mixed model made no positive calls at either prespecified threshold on either run. A frozen synthetic model scored 0.5941 and 0.5928, retaining four of the 20 positives at the looser threshold on both runs. The repeat used the same material in a different execution environment. The frozen model remains a reference and provides no independent test of transfer or legibility.

### 4.6 Training effects on sensitivity and false detections

*76 entries: 8 strong, 42 moderate, 20 weak, 6 without evidence.*

- A repaired 3D ink network raised the ink found on its own training labels from 1,165 to 3,834 of 5,626 points. On one check scroll it passed. On the next, false marks rose from 91 to 177 of 893 (R0385).
- Training on its own confident answers, with a 90% limit, accepted a point as ink 8,864,351 times and as blank 141 times (a point counts each time it is used). Ink found fell from 88 to 70% and false marks from 76 to 45%, where 5% was allowed (R0452).
- We added an output to the network that says "this is not papyrus". It silenced simulated noise and raised false marks on real papyrus from 2,807 to 3,151 of 4,965 (R0453).
- A public ink network was trained further to stop false marks. It still ranked ink above blank papyrus as before, but the ink it marked fell from 11,185 to 7 of 79,282 pixels (R0450).
- Four small trainings learned their labels almost without error (98 to 100% of the ink, no false marks). On neighbouring crops they ranked ink above blank in 6 to 49% of pairs, where chance gives 50% (R0386).
- Training the strongest public 9 micrometre network further made it worse on a scroll left out: the score for agreement with the ink map of a sharper scan fell by .022 (95% range .011 to .034) (R0449).
- Letting the ink task also train the sheet task raised the unrolling score by .026. Shuffled ink labels raised it by .031, and both lie within the spread between training runs (R0454). Simulated data only.

Most of these used the same few labelled fields of a few scrolls. We read them as a verdict on training with those labels, not on training.

**Matching training conditions.** We crossed two network architectures with simulated and photograph-derived targets. Each pair shared starting weights and sampling plans, with two seeds and one of three papyri held out in turn. Across 646 mixed fields, photograph supervision increased the fraction of selected points on ink by 1.78 percentage points for a U-Net (95% spatial block interval −0.21 to 3.81) and 1.49 for a plane-group ResNet (−0.49 to 3.37). Neither comparison resolved a gain. In a separate experiment we moved 23 PHerc. 500P2 training labels using two ink maps. On the other three papyri the hit fraction changed from 18.19% to 18.84% (+0.65 points, −0.27 to 1.56). Ink covered 19.97% of the searched area. The repositioning had no clear benefit for transfer.

*Others.* Self-made labels are known to amplify errors [27], and pretraining gave little on two large medical tasks [28]. The opposite is also on record. Self-made labels helped object detection at every data size [29] and the first letters found in a scroll [24], and refined by experts they helped to read a whole one [1]. Pretraining on 39,000 brain scans did improve 3D segmentation [30].

**Follow-up on reader selection.** A mixture of three ink readers trained on procedural scenes reduced mean Brier error on twelve held-out scenes from 0.15965 to 0.14874 relative to uniform weighting. Mean average precision fell from 0.15145 to 0.14966. Of 115 historical reader contexts, none passed all checks on training history. In a separate letter experiment, none of six additional calls on the rolled targets repeated on measured bins at nominal scale. These outcomes limit the case for changing the deployed reader even where a probability score or a photograph benchmark improves.

A later check on PHerc. 211 and 800 separated classification from placement. At four selected features, replacing the output layer while preserving the original positions left all leading classes unchanged in the tested fold. Searching again for the best position changed three of the four. The two procedures therefore answer different questions. No reference transcription was available to establish a gain in accuracy.

### 4.7 Threshold selection and postprocessing

*109 entries: 18 strong, 50 moderate, 40 weak, 1 without evidence.*

**A ceiling is quicker than tuning.** For our 3D ink networks the best cutoff that could exist, chosen with the answers in view, stays under 42% of the ink at 5% false marks on PHerc. 139 and under 10% on PHerc. 1667, where 50% was asked. On PHerc. 9B an average of networks reached 64.7%, but each labelled field there holds only ink or only blank points, so that figure is hard to read (R0526).

**One cutoff was simply too strict.** For the public 9 micrometre networks, lowering it raised the known strokes shown on PHerc. 841 from 32 to 53%, for .3% false ink on blank papyrus and 1.4% on the back (R0550). After that, thirty ways of tuning, tried on PHerc. 814, gained at most .9 points when only the blank front was held at 1% false ink (R0530).

**The error criterion changes the ranking.** With false ink capped at 1% on both blank front papyrus and the back, a procedure that sets the cutoff sheet by sheet recovered 59.5% of known stroke length on PHerc. 841 compared with 49.4% for one fixed cutoff. The corresponding values were 38.3% and 33.5% on PHerc. 814, and 33.7% and 49.1% on five photographed fragments (R0529°). The caps allowed unequal error rates. On PHerc. 841 the sheet-specific procedure marked 0.96% of blank front papyrus compared with 0.11% under the fixed cutoff.

**Transferring a cutoff to another sheet.** For an earlier unfiltered rule, we omitted one sheet at a time and chose the cutoff giving mean back coverage closest to 1% on the remaining sheets of the same roll. Calibration from the evaluated sheet’s own back increased mean stroke recovery by 3.76 percentage points over that comparator on three PHerc. 841 sheets and 1.48 points on nine PHerc. 814 sheets. On PHerc. 841, mean back coverage was 0.98% under individual calibration and 1.88% after transfer. These differences reflect the effect of transferring a threshold without enforcing equal realized back coverage.

**Isolating the effect of calibration.** At matched back coverage we compared scaling by each sheet’s back alone with no scaling. Giving sheets equal weight, the changes in recovered stroke length were +2.95 percentage points on three PHerc. 841 sheets (95% sheet interval −5.76 to 10.22), +0.95 on five held-out PHerc. 814 sheets (−2.26 to 4.44) and +7.28 on five photographed fragments (−4.02 to 16.74). All three intervals included zero. Weighting by stroke length reversed the sign on PHerc. 814. On the fragments, the fraction marked on the presumed blank front rose from 1.69% to 3.34%. The evidence for a gain depends on how errors and sheets are weighted.

**Filters removed the writing.** Three strict limits at once kept 14 of 4,697 known ink points (R0546). All fifty automatic exclusion rules were switched off. For 36 of them no comparison with known ink is on record (R0528).

**A gain for the eye can be a loss for the program.** Lower cutoffs let a letter classifier name 64 instead of 56 of 148 known letters, but also 49 instead of 15 of the same letters scrambled. On a second set of 302 it named 36 right instead of 45 (R0533).

*Others.* Weak detectors gain on overlap scores by marking more [31]. Averaging over turned copies mostly helps on photographs but also turns some right answers wrong [32], and it gave small gains in cell segmentation [33]. In our tests it helped on one scroll and hurt on another (R0556).

### 4.8 Language constraints and reflected controls

*36 entries: 7 strong, 13 moderate, 13 weak, 3 without evidence.*

- 188 Greek words and parts of words fitted one faint row, and 124 fitted its shuffled signs (R0650).
- A search of 1,963 surviving Greek works matched 0 of 115 readings. The same search found known copies in only 3 of 400 tries, so its silence says nothing.

**Recounting the published maps in R0069.** An earlier comparison pooled rotations and gave 1,616 asymmetric capital calls on the original maps and 1,634 on their reflections. This near balance was originally interpreted as evidence against writing. That interpretation was withdrawn because rotating a reflection can restore the appearance of several asymmetric capitals. Before examining the individual archived detections for this recount, we specified separate counts at the two rotations. Of 1,760 maps, 523 were excluded by filename under existing restrictions. All remaining 1,237 coarse maps on ten scrolls had matching detections and verifiable sampling support. At a cutoff of 0.50 we placed all three sizes in physical coordinates and let calls to all classes compete within 2.7 mm before counting the nine asymmetric classes.

At the stored orientation we counted 8,278 original and 8,593 mirrored calls. At 180° we counted 8,377 and 8,655. Reflections yielded more calls on seven scrolls in the first comparison and eight in the second. Upright direction was unknown. Possible overlap required grouping all maps on each scroll, leaving only one unit per scroll for the paired test. These are descriptive totals. Neither balance nor a mirror excess establishes the absence of writing. The eligible sample differs from the historical one. The recount also pools sizes, whereas the R0389 comparison counts them separately.

**Changing the reader.** On the three PHerc. 841 maps, suppressing nearby calls across sizes gave the reference reader 38 asymmetric capitals on the originals and 15 on reflections. Hendrick’s Greek LineNet [50] returned one and six at the same numerical cutoff of 0.50. One reader classifies windows and the other decodes lines. The reversal shows that an excess depends on the reader and its calibration. Neither count measures the proportion of letters correctly named.

*Others.* On clean text such models do well: Ithaca restored 62% of artificial gaps alone and 72% together with two graduate students, who reached 25% alone [34]. On two new papyri another model fell from 73.5% to 62.5 and 37.2% [35], and vision-language models write fluent wrong words on printed Greek [36].

### 4.9 Runtime, numerical agreement and coverage

*118 entries: 25 strong, 57 moderate, 18 weak, 18 without evidence.*

| Change | The part | The job | Entry |
|---|---|---|---|
| Solver for turn numbers in a tracer | 4 to 9 times | tracing step at most 1.23 times from this change alone; tracing and joining 1.5 times (929 to 599 s) with a second one | R0674 |
| Yes or no mask in one step of sheet finding | 10 to 38 times | 1.00 to 1.15 times | R0708 |
| Reused connection to the scan store | 4.7 times, one download at a time | 1.6 to 1.8 times slower with 32 or more at once | R0706° |
| Unpacking scan blocks on the graphics card | 5 times | price of a run unchanged | R0692° |
| Multiplying matrices in 8-bit numbers | up to 1.99 times | 4.5 to 13.7 times slower with the conversion | R0678 |
| Eighteen tuned programs for the graphics card | fewer clock cycles | best .7% faster; the unchanged one varies by .4% | R0677 |

**Table 7.** Speed of the part and of the larger step or job around it, for changes that were dismissed or disappointed. Rows 3, 5 and 6 time one stage only.

These are the changes that disappointed, so they do not show how often a faster part pays. Others in the same program did pay and are not in this list.

**Equal on paper is not equal in the file.** A library's "deterministic" mode gave wrong values for 77 to 97% of numbers in one network (R0699). To get the same bytes on another maker's chip we copied the order in which NVIDIA's programs add numbers. That gave equal bytes in 12 of 46 outputs, while the final maps differed by one grey step at most (R0671). A network in whole numbers was exact on two graphics cards and a processor, but ran 8 to 9 times slower (R0698).

It took months to settle how equal is equal enough. The rule now used accepts a small, explained difference from a run that is known to be exact. The first rewrite of the ink networks met five of six points and was refused on the sixth, because one block, whose numbers had outgrown their format, was only reported and not drawn again as the rule asked. Its successor is in use (R0676).

*Others.* That the untouched part of a job caps the gain of the whole was argued in 1967 [38], and one network can give different outputs across many platforms [39]. Large gains for the whole job are possible: public ink networks for these scrolls, rewritten with own programs, are reported to run 7.6 to 19 times faster end to end [40]. Eight-bit whole numbers made medical networks 2.0 to 2.7 times faster at almost no loss, for the network alone [41].

**Agreement across hardware.** On eight test squares, a tensor processing unit (TPU) and a host processor agreed on all 2,359,296 Reader V5 outputs. One forward map of PHerc. 841 also matched the graphics-card fingerprint. We then ran the full reverse pass on a T4 graphics processor and a v5e tensor processing unit. The two reconstructions of the integer network produced the same checksum for the first tile’s logits and for all 1,255,450 saved intensities combined after 453 tiles. The comparison concerns one surface. The original graphics-card log for the twelve-site ink_9um experiment remains missing. We regenerated all twelve scan inputs and verified their stored checksum prefixes. In the fresh ink_9um comparison, a T4 and a v5e-1 produced matching full SHA-256 digests for 24 directional maps and all 12 pairs across six sites each on PHerc. 1203 and 1545. This comparison covers twelve sites. The two directions share scan data. A separate V4 port retained full precision after lower-precision variants changed saved pixels. On twelve disjoint regions across three scrolls the final sum had the largest individual effect in all twelve V5 comparisons. Convolution order ranked first in all twelve V3 comparisons.

**Changing the tile grid.** In a separate T4 comparison we held the 440,605 supported positions in 12 windows on three PHerc. 841 surfaces fixed. Changing from 32-bit arithmetic to float16 moved eight decisions across 0.50. Shifting the float16 grid by 96 pixels moved 5,072 decisions across the same threshold relative to float16 on the original grid. Reproducing the numerical format alone cannot ensure agreement if the tile boundaries change.

**A reproducible turn assignment.** On a saved PHerc. 1299 graph, the original and patched solvers reached the same objective of 1,528,443 in 97 cuts on both Apple ARM64 and x86-64. All 28,613 saved turn values matched byte for byte. The two patched settings used the same scalar code on ARM64. This internal check establishes portability for one serial graph calculation. It leaves the full tracer and the physical correctness of the turn labels untested on ARM64.

**Coverage at two resolutions.** We compared predicted papyrus volume at eighth-size and full resolution in 1,117 original census boxes from 30 acquisitions. We omitted two previously sampled acquisitions with unresolved review windows. The median acquisition ratio was 0.9997 and the pooled ratio was 0.9975. The original boxes favoured predicted surfaces. Agreement between resolutions gives no independent calibration of the physical area available for reading.

Screening measured coverage of a reference reader. On 148 sheets, the Direct20 rule retained every contributing input tile for the 49,406,710 off-centre V5 pixels at or above 0.35. This comparison gives no recall estimate against annotated ink and leaves the original throughput target of R0702 unchanged. In model approximation, a distilled reader ran its neural stage 15.30 and 83.73 times faster on two graphics-card types across 360 depth maps, but missed 81.3% of V5 positives on PHerc. 172 at the tested threshold. Exact resident implementations improved sustained time over the earlier parallel reader by factors of 1.0110 and 1.0132 on the respective devices.

Layout timings concerned the assembly of existing maps. For example, on PHerc. 139 the earlier layout took 243 seconds, a fresh optimized run 56 seconds and a cached run 17 seconds. On PHerc. 1451 the corresponding times were 390, 152 and 86 seconds. These timings quantify the cost of layout and cannot be substituted for reader throughput or a test of sheet identity.

**Gradient accuracy.** A separate test on a v5e tensor processing unit used the original 2.9.0 software stack. Default and highest precision produced the same native gradients. Rewriting the two derivative operations lowered maximum errors against a double-precision calculation from 0.000409 to 0.0000000215 for inputs and from 0.0196 to 0.00000250 for weights. A forward-output comparison alone would have missed this discrepancy. Its effect during training remains unknown.

**Effect on sheet classification.** Rewriting the six transposed convolutions on one PHerc. 172 crop changed 442 voxel decisions. Against the published recto band, 212 became correct and 230 became incorrect. Dice changed from 0.086202 to 0.086212. The reference was a proofread, thickened band derived from automated segments. A changed voxel may have no effect on the path of a reconstructed sheet. The experiment measured band overlap only.

### 4.10 Registration and execution of comparisons

*138 entries: 56 strong, 33 moderate, 15 weak, 34 without evidence.*

- **Planned is not done.** Of 415 pass marks and decision rules registered in four programs, only 171 could have been computed by a real run at the end of August (R0791).
- **A holdout kept in words is not kept.** Programs of at least five lines of work read places that were or may have been reserved, because no list existed that a program could check (R0796).
- **Count what is independent.** Counted by 20 pairs, one result had an evidence value (an e-value, where 20 is about the 5% level) of 95,602. The pairs came from five segments, and counted by those it is 10.5 (R0789). With two test regions, a useless method passes one time in four (R0798).
- **Results can be lost.** 248 result views, two files each, were computed again. 152 came back bit for bit at the first pass and 95 more after repeats; one never did in 31 tries (R0794).

*Others.* In psychology, registered reports support their first hypothesis in 44% of cases, ordinary papers in 96% [42]. Most software projects have at some time had documents that name deleted code [43], and unsupported numbers in papers by AI agents mostly come from the wrong run or measure [44]. Section 5 shows a related fault in our own notes.

**Blinded reassessment of R0791.** An assistant from another model family reviewed 40 sampled rules in the August and December code without seeing the earlier decisions. It agreed with the original audit on 38 August ratings (Cohen’s κ = 0.89). The informed and blinded readers each identified five rules that became computable by December, four in common. The run records documented real evaluations for only two sampled rules. Counting rules that the software could execute therefore answers a different question from counting completed tests.

**Fault choice.** In seven deliverables, the existing tests and tests contributed during review all passed on unchanged source. When both sets faced the same 36 changes, the existing tests alone detected 14, review tests alone detected 19, and both detected three. In five further deliverables, new checks adapted from historical review calculations detected 14 of 18 changes, compared with 13 for the existing tests. The reviews informed the choice of faults. These follow-up results show how tests can cover different errors within a program and leave the original 1,109 register entries intact.

## 5. Dismissals that did not hold

Ten entries are no longer rejected (9 publication-cleared entries shown in Table 8; 1 embargoed entry omitted), and 84 are reversed in part. They stay in the register, marked, because their history is the lesson. Only one of them counts as a plain failure (R0297°). The others had been parked, left out, held back for tiny differences, thought impossible, or judged too strict, too slow or not worth the time.

| Approach | First verdict | What replaced it | Entry |
|---|---|---|---|
| Averaging the letter scores read from the maps of two ink networks, and asking both to agree | 14 right against 11 of 27, not enough | the standing letter rule: 56 of 136 right, 3 wrong (2 in a later recount), 0 of 148 backs; it lowers false names, not misses | R0297° |
| Closing small holes inside a traced piece | parked | passed on 25 December: 91 right names with holes closed, 26 with holes open; now standard | R1098° |
| Quick mode of the tracer | other output than the public tracer | accepted by the owner; .65 to .92% of the main part's patches on another turn | R0673° |
| Bigger batches in the ink networks | last digits differ | in the approved programs | R0690° |
| Joining small steps in the ink networks | held back when the owner asked for no difference at all | in the approved programs | R0747° |
| Compressed copies of the scans | slower | a faster reading program; now standard | R0740° |
| A simple method as the floor every new one must beat, with zero tolerance | judged too strict | adopted by the owner; no record of a contest that used it | R0054° |
| The known column of PHerc. 172 as a test place | thought to lie on no public surface | found on one the same morning, 24 December; in use since, for training as well as for tests | R1060° |
| Repeating a finished run for its paper trail | judged not worth it | accepted, and its method reused | R0871° |

**Table 8.** No longer rejected (9 publication-cleared entries shown; 1 embargoed entry omitted).

Three patterns stand behind the reversals (the two publication-cleared examples are shown below; the third rested on an embargoed specimen):

- **It worked in another form.** Agreement of three traces made from one picture failed as an alarm (R0263). Cutting where two traces made from different pictures disagree is now the standard step (R0262°, R0535).
- **The pass mark changed.** Changes that altered the last digits were refused on 24 December because equal bytes were asked, and accepted later that day, when the owner approved the rewritten networks (R0690°, R0747°).

Some texts in our own repository still state the old verdict. Anyone using it should go by the register.

## 6. No verdict: waiting for a run or for data

At the historical cutoff 250 entries had stopped for lack of runs or data or had never been adequately tested. (Table 1 has 253; three of those are no longer rejected.) For 213 entries we found no evidence for or against the method. For each one the register names the exact run or data it needs. About half (128) wait for free computing for which we found no run, 31 for paid computing, 31 for people's time and 19 for a new scan or the raw X-ray projections; 41 need more than one of these or are described in the row. On 28 December we went through the 78 entries that seemed to need paid computing. Three small cuts were worth asking for and were made the same day for $0.76 (below), four entries had been settled or drawn in the meantime, and 36 ask for work that the project does not do now, mostly teaching a network. Several entries share the same need: about thirty real sheet contacts marked by hand (R0927°), the raw projections of one scan (R0926), new beam time (R0932°), and ink labels made by people on scrolls that no network has seen (R0943). Table 9 lists some small ones.

| Entry | Test specified on 28 December | Effort or subsequent outcome |
|---|---|---|
| The third public network for sharp scans (R0951) | whether it stays quiet on blank papyrus of PHerc. 332: 120 marks and 120 bare spots | free, one short session on a graphics card |
| The papyrus around every named letter (R0979) | how much of it lies on the maps drawn by 28 December | free, nothing to draw |
| A stricter limit for a page to count (R0977) | one run of the finished checking program on 44 saved maps | Completed on 31 December. The native condition failed the bad-link criterion. |
| Another maker's sheets of PHerc. 1482p (R1097) | count four boxes again with the corrected placement | about one processor hour |
| Phase setting, a choice made when a scan is computed from its X-ray pictures (R0929) | compare known ink on public builds of one scan of PHerc. 139 | free, one short drawing run |

**Table 9.** Examples from the 28 December register, with subsequent outcome for R0977 (one embargoed entry omitted).

**Subsequent test of R0977.** The preregistered rule required at least 20 judged locations on the same page within 192 voxels of an accepted location, including the location itself. At least half had to be accepted. From 43 blocks on the flat fragment PHerc. 343P, the original random draw selected 22. The other 21 remained unopened. We recovered the 44 prediction maps for the native scans and a paired condition with the gaps between sheets closed synthetically. We reconstructed all 44 scan arrays and matched the original file and array checksums. We reran the model traces, checked the archived ridge traces and compared the retained locations with seven published reference sheets.

The native condition yielded 606 locations with known answers. Bad links accounted for 1.87% of the evaluated links, above the prespecified maximum of 1.50%. Wrong turns accounted for 0.49%, within the 0.50% limit. None of five blocks with at least 50 eligible locations exceeded 5% bad links. The percentages use links as the denominator. The minimum sample size uses locations.

With synthetic closure, 204 locations qualified, fewer than the required 230. The observed rates were 0.95% bad links and 0.05% wrong turns. For blocks with less than 30% initial acceptance, pooling the conditions yielded only 78 locations, all from the modified scans. These two comparisons remain inconclusive. Under the original decision rule a failure in any adequately sampled condition rejects the procedure. The native result therefore rejects this particular 50% threshold. It does not establish that every local acceptance rule fails.

**Four such runs, made on 28 December.** They needed nothing but maps that were already drawn. For each one the pass mark was written down before the count. All four failed:

- **Cuts that lean through the sheet.** The idea was that ink stays in place on a slanted cut while a fibre moves. On PHerc. 814 only 63 to 79 of 100 known strokes stayed, where 80 were asked. The cause is depth, not slant: a straight cut moved by 4 voxels loses as many (R0948).
- **Carrying torn sheets past their edges.** On PHerc. 826, 64 of 100 marks less than 1 mm from an edge came back (95% range 60 to 72). That is far more than the 27 without the extra rim, but 90 were asked (R0949).
- **A quick first pass that skips empty papyrus.** On 73 sheets it lost nothing and skipped at most .14 of 100 squares, where 20 were asked, so it saves nothing (R0702).
- **Searching for titles as lone lines.** Tried for the first time on a title that is known, the published one of PHerc. 172, the search did not find it. The empty searches on other scrolls therefore say nothing (R1057).

Two of these four change what the older results mean. The extra rim helps and still misses its mark, and a title search that cannot find a known title cannot rule one out. That is why a dropped idea should get its one cheap run before anyone cites it as rejected.

**Three small cuts, made on 28 December for $0.76.** Again the marks were written down first.

- **How often a real letter falls away on a second cut.** Of 140 printed letters of PHerc. 172, 39 were named right on the first drawing and could be used on the second; 22 of them were named right again (56%, 95% range 41 to 71). Two of nine wrong names came back too. We had asked for at least 80% before a failed second cut may count against a letter, so it may not (R0294).
- **Eight proposed letters recut in a separate test (R0256°).** Four were assigned the same name again. We compared the seven archived anchors for those eight letters with the 48 registered locations that had usable recuts in the earlier study. One anchor represented two letters. None of the single-letter anchors uniquely matched a registered location on the same specimen and scan within eight voxels. We therefore kept the counts separate.
- **Proposed continuation across a gap on PHerc. 172 (R1099).** The 28 December record described apparent extensions of 3–5 mm and approximately 2 mm, reducing an estimated 4–6 mm gap to at most 1.6 mm in that view. The proposed crossing disappeared in a fourth crop. In the later raw-scan review, 51 of 166 candidate courses passed a geometric screen, but the physical layer check also failed for all 39 intact controls. The available test could neither identify a break nor validate an extension. The original measured boundaries remain the basis for interpretation.

Eleven entries were open at the register cutoff because work was in progress, records conflicted or decisions were outstanding. One of them affects many others. A rule set by the owner in December says that tests of ink count only on scans of about 2 micrometres, while most letters proposed since rest on maps of 9 micrometre scans (R0800).

## 7. Pass marks that moved after the numbers were seen

33 entries turned on a rule that was changed, picked or read differently after the result was known, and 124 entries, these 33 among them, carry a note on how their pass mark was set or changed. We list them apart because the verdict depends on the rule. By our own reading 20 of the 33 changes let a result through or favoured the method, 7 were stricter or took a claim back, and 6 made no difference to the outcome.

The largest case concerns joined sheets. The pass mark was at most .5 changes of sheet in 100 steps (one step is 40 voxels along a known piece). As first counted, three of six scrolls passed (.42, .43, .44 against .56, .61, .72). When small shifts on the same sheet no longer counted, all six passed (.11 to .30). An agent proposed the change and the owner accepted it, with the first numbers known. If a third of those shifts were real changes, all six would still pass, at .21 to .40. Of 13 sets joined later that pass by the new count, only one would pass by the old one; the others come to .57 to 1.18 (R0031). In another case a scroll that had missed the pass mark at .51 was judged again at four times as many places and passed at .47 (R0056). Both counts should always be printed together.

Others went the other way: a stricter pass mark for rows of writing withdrew earlier claims (R0023).

*Others.* Setting the hypothesis after the results is an old problem [45], and so is choosing the analysis after seeing the data [46]. It has been argued that only some forms do harm [47]. The register gives the old and the new verdict wherever both are on record.

## 8. How much weight each "no" can bear

| Kind | Strong | Moderate | Weak | None |
|---|---|---|---|---|
| Tested and failed | 97 | 262 | 179 | 2 |
| Worked, did not transfer | 18 | 43 | 17 | 0 |
| Worked, too slow or costly | 2 | 10 | 0 | 2 |
| Stopped for lack of runs or data | 1 | 3 | 33 | 89 |
| Replaced by something better | 78 | 84 | 18 | 11 |
| Rule changed after the numbers were seen | 5 | 17 | 6 | 5 |
| Never properly tested | 0 | 0 | 3 | 124 |

**Table 10.** Strength of the evidence by kind.

Fewer than one plain failure in five is strong evidence. The following are the ones most easily oversold, and should not be quoted as "does not work":

- the early filters of August, judged on 10 to 84 slices of a test bench later found unfit;
- everything tested on simulated scrolls only;
- ink detection without a traced sheet: our own version failed because one of its tests without ink fell just outside the allowed range, and other teams report that the idea works (R0006);
- averaging the maps of two ink networks (another pair than in Table 8), which was better on all three measures and all three surfaces and still missed its pass mark (R0542);
- flood filling, whole-stroke detection and the model that weighs many signals, for which we found no fair trial on real labels (R0966, R0305, R0788);
- the test of whether marks repeat between scans (R0270), whose own positive controls failed altogether or for faint strokes.

A letter that did not come back on a second tracing is not a failed letter. On known writing the rule used for naming letters misses 59% of 136 letters that are there and names none of 148 blank backs. Those letters are the easy case, because the ink networks had been trained on parts of one of the two scrolls. On PHerc. 814, read with one ink network instead of two, it names none of 62 (R0022). A no from it says little; a yes says more. A second cut has the same weakness: 17 of 39 printed letters that had been named right were not named again (R0294). On 27 December the owner ruled that a weak score alone does not take a reading out: 490 readings that had been struck or passed over went back on the list (R0020). Letter candidates are the subject of a companion paper and are not judged here.

## 9. Limits

- **Only dismissals.** The register holds only what was dismissed, so it gives no success rate, neither for this program nor for the field. Words such as "often" in section 4 refer to the entries listed.
- **One program.** One set of agents, tools and habits. A method that failed here may work in better hands.
- **AI wrote, graded and checked the register.** The same kind of model did the work, wrote the notes and searched them, which is the shared-source problem of section 4.3. The checks against machine records depend on it least. No person has reviewed the register.
- **Kinds overlap.** Two graders agreed on the kind of two entries in three (section 3).
- **Examples were chosen.** Section 4 quotes the clearest cases, and small counts in the tables have wide ranges, which the register gives where they were worked out.
- **Answer keys.** Much of the ink work is scored against another network's map of a sharper scan, not against ink seen by a person.
- **Machine records.** For 463 entries the historical check reached a written report only. Private archives subsequently supplied inputs for some analyses. A missing file in the repository does not establish that the original observations were lost.
- **The search has edges.** Files in the shared drive were searched by name, not by content. A use that was removed from a file more than three versions ago would not show. The register search could not retrieve unrecorded work. It ended on 27 December at 23:36 UTC, with selected results from 28 December added manually. The comparisons reported through 31 December were reviewed separately. "No record of use found" means no more than that.
- **Sources.** Two of the 47 sources, the contest write-ups [12, 13], could be read only as search excerpts.
- **Overlap.** Entries differ in size, some share data, and one idea can appear in two tests.
- **Withheld embargoed subset.** 163 entries touch an embargoed specimen and their specimen-specific measurements are omitted pending organizer clearance through 25 June 2027.

## 10. Conclusions

Only 97 of the 540 tested failures in this register carried strong negative evidence. Later work reversed 94 of 1,109 dismissals in whole or in part. Matched controls showed why the scope of a verdict matters. A reader located copied outlines even when they contained apparently bare tissue. A detector recognised most supplied crossings yet found few of those crossings when required to locate them. Both findings identify a specific weakness in the evaluation. Future tests should report how candidate locations were chosen, how often a relevant negative control triggered the detector and what fraction of the intended sample the procedure reached.

## 11. Contributions and acknowledgements

AI agents under the direction of the project lead designed, ran and reviewed the work, in several groups on Claude and Codex. Claude agents prepared the original paper and register. Codex agents conducted the subsequent archive checks and analyses and revised the manuscript. Scans, published surfaces, labels and several models come from the Vesuvius Challenge and its partners, and the fragments from EduceLab at the University of Kentucky. The scrolls belong to their holding institutions, among them the National Library of Naples and the Institut de France. The ink networks called Reader V3 and Reader V5 are by Domenico Russo; the tracer HerculeX is by Adam Betka; ink networks and surface sets by R. Conte (Argus) and Qualzz20 (ATLAS) were used; VC3D is by EduceLab and contributors. The modern carbonized roll was made and scanned by NIST. Greek texts come from Perseus, First1KGreek and papyri.info, and letter photographs from the ICDAR 2023 set, each with its library's own terms.

## 12. Data and code availability

**Public repositories (`mh0pe`, MIT license):**
- Portfolio worklog, benchmark archive, equivalence proofs, and preprints: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog)
- Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and Lean 4 proofs: [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps)
- Shared `vesuvius_core` package, portable C/OpenMP CT kernels, and screening helpers: [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators)
- Ink-map review skill and negative-control workflow: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill)
- Local sub-voxel registration across rebuilt `vctomo-pag1000` scans: [mh0pe/marks-between-scans](https://github.com/mh0pe/marks-between-scans)
- Two-trace layer-switch cutting/joining and turn/geometry QA solvers: [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin)

**Public Hugging Face models and datasets (`mh0pe`):**
- Frozen 4-fold Greek letter classifier (`B2`): [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) (**CC BY-NC 4.0**)
- Paired and single-view damaged-crop adapters: [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) (**CC BY-NC 4.0**)
- Geometry-only flattened papyrus surface atlas (23 specimens): [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) (**CC BY-NC 4.0**)
- ATLAS-30K layout crosswalk (29,359 public prediction canvases across 36 specimens): [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) (MIT)

**Sibling public preprints in this series:**
- [Paper 02 — Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans](02-negative-controls-cross-resolution-ink.md)
- [Paper 04 — Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri](04-simulated-stroke-and-photo-supervision-transfer.md)
- [Paper 06 — Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography](06-identifying-written-face-from-ct-fibres-and-gaps.md)
- [Paper 13 — Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators](13-numerical-reproducibility-of-papyrus-ink-maps.md)
- [Paper 14 — Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches](14-non-uniqueness-in-exact-turn-assignments.md)
- [Paper 19 — Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage](19-papyrus-surface-area-census-34-scans.md)

**Community & upstream credits:** Scans, surface predictions, and evaluation tools used across this program draw on work by community researcher `forrest` (Forrest McDonald; public prediction canvases), Domenico Russo (`Reader V3` and `Reader V5`), Adam Betka (`HerculeX`, MIT), R. Conte (`Argus`), Qualzz20 (`ATLAS-30K`), EduceLab (`VC3D`), and the US National Institute of Standards and Technology (NIST; modern carbonized test roll).

**Scope & limitations on redistributed artifacts:** The internal 1,109-entry register, raw intermediate run logs, third-party non-commercial ink-network weights/maps, and the `163` entries touching an embargoed specimen remain offline pending separate artifact review and organizer publication clearance through 25 June 2027. No `PHerc. 1447` measurements, reserved holdout scores, or unapproved candidate readings appear in this public preprint.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085, 2026. https://arxiv.org/abs/2606.29085
2. Vesuvius Challenge. Open Problems: Why Reading Every Herculaneum Scroll Is Still a Challenge. scrollprize.org, last updated 14 October 2026. https://scrollprize.org/2026_open_problems
3. Annie Franco, Neil Malhotra, Gabor Simonovits. Publication bias in the social sciences: Unlocking the file drawer. Science 345(6203), 1502-1505, 2014. https://research.ceu.edu/en/publications/publication-bias-in-the-social-sciences-unlocking-the-file-drawer/
4. Florian Karl, Lukas Malte Kemeter, Gabriel Dax, Paulina Sierak. Position: Embracing Negative Results in Machine Learning. ICML 2024, PMLR 235 (arXiv:2406.03980). https://arxiv.org/abs/2406.03980
5. Douglas G. Altman, J. Martin Bland. Absence of evidence is not evidence of absence. BMJ 311(7003), 485, 10.1136/bmj.311.7003.485, 1995. https://pmc.ncbi.nlm.nih.gov/articles/PMC2550545
6. Vesuvius Challenge and Kaggle (hosts). Vesuvius Challenge - Surface Detection: overview, data description and metric summary. Kaggle competition, 13 November 2025 to 27 February 2026. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/overview
7. Nicolas Klenert, Finn Schwoerer, Noushin Hajarolasvadi, Siloe Bournez, Tobias Arlt, Heinz-Eberhard Mahnke et al. Improving the Identification of Layers in 3D Images of Ancient Papyrus using Artificial Neural Networks. WACV 2025 Workshops (VisionDocs). https://openaccess.thecvf.com/content/WACV2025W/VISIONDOCS/papers/Klenert_Improving_the_Identification_of_Layers_in_3D_Images_of_Ancient_WACVW_2025_paper.pdf
8. Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, Aaron Roth. Generalization in Adaptive Data Analysis and Holdout Reuse. arXiv preprint, 2015. https://arxiv.org/abs/1506.02629
9. Gavin C. Cawley, Nicola L. C. Talbot. On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation. Journal of Machine Learning Research 11(70), 2079-2107, 2010. https://www.jmlr.org/papers/v11/cawley10a.html
10. Rebecca Roelofs, Vaishaal Shankar, Benjamin Recht, Sara Fridovich-Keil, Moritz Hardt, John Miller et al. A Meta-Analysis of Overfitting in Machine Learning. NeurIPS 32, 2019. https://papers.nips.cc/paper/9117-a-meta-analysis-of-overfitting-in-machine-learning
11. Cong Gao, Benjamin D. Killeen, Yicheng Hu, Robert B. Grupp, Russell H. Taylor, Mehran Armand et al. Synthetic data accelerates the development of generalizable learning-based algorithms for X-ray image analysis. Nature Machine Intelligence, 2023. https://doi.org/10.1038/s42256-023-00629-1
12. Vesuvius Team (1st place). 1st Place Solution for the Vesuvius Challenge - Surface Detection Competition. Kaggle write-up, 27 February 2026. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/writeups/1st-place-solution-for-the-vesuvius-challenge-su
13. risk of overfitting (2nd place). 2nd Place Solution Vesuvius Challenge - A postprocessing win. Kaggle write-up, 28 February 2026. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/writeups/2nd-place-solution-vesuvius-challenge-a-postproc
14. Oksana Samko, Yu-Kun Lai, David Marshall, Paul L. Rosin. Virtual unrolling and information recovery from scanned scrolled historical documents. Pattern Recognition, 2013. https://doi.org/10.1016/j.patcog.2013.06.015
15. John C. Knight, Nancy G. Leveson. An experimental evaluation of the assumption of independence in multiversion programming. IEEE Transactions on Software Engineering SE-12(1), 96-109, 1986. https://ieeexplore.ieee.org/document/6312924/
16. Robert Geirhos, Kristof Meding, Felix A. Wichmann. Beyond accuracy: quantifying trial-by-trial behaviour of CNNs and humans by measuring error consistency. arXiv:2006.16736 (NeurIPS 2020). https://arxiv.org/abs/2006.16736
17. Yiding Jiang, Vaishnavh Nagarajan, Christina Baek, J. Zico Kolter. Assessing Generalization of SGD via Disagreement. ICLR 2022 (arXiv:2106.13799). https://arxiv.org/abs/2106.13799
18. Joseph Balmaceda (abundantjoe). winding-sync: automatic relative winding constraints from CT, reconciled by L1 integer synchronization. GitHub repository (MIT), 2026. https://github.com/abundantjoe/winding-sync
19. Adam Gibson, Kathryn E. Piquette, Uwe Bergmann, William Christens-Barry, Graham Davis, Marco Endrizzi et al. An assessment of multimodal imaging of subsurface text in mummy cartonnage using surrogate papyrus phantoms. Heritage Science 6, 7, 2018. https://doi.org/10.1186/s40494-018-0175-4
20. Douglas Seiler, Jacob Michael LaManna, Michael McOsker, David Kreimer, Michael Cyrus Daugherty, Jens Dopke. A model carbonized papyrus scroll opens a novel path to identifying readable scrolls of the Herculaneum Library. PLOS ONE 21(9), 2026. https://doi.org/10.1371/journal.pone.0353485
21. Giorgio Angelotti, Federica Nicolardi, Paul Henderson, W. Brent Seales. Ink detection from surface topography of the Herculaneum papyri. Scientific Reports 16, 27835 (preprint arXiv:2603.27698), 2026. https://doi.org/10.1038/s41598-026-58467-1
22. Clifford Seth Parker, Stephen Parsons, Jack Bandy, Christy Chapman, Frederik Coppens, William Brent Seales. From invisibility to readability: Recovering the ink of Herculaneum. PLOS ONE 14(5), 2019. https://doi.org/10.1371/journal.pone.0215775
23. Oleksandr Korotetskyi, Michal Haindl. Volumetric Texture Analysis for Unsupervised Ink Detection in Herculaneum Papyri. CAA2026 proceedings community, Zenodo. https://doi.org/10.5281/zenodo.20766169
24. Vesuvius Challenge. First word discovered in unopened Herculaneum scroll by 21yo computer science student. scrollprize.org, 12 October 2023. https://scrollprize.org/firstletters
25. Emmanuel Brun, Marine Cotte, Jonathan Wright, Marie Ruat, Pieter Tack, Laszlo Vincze et al. Revealing metallic ink in Herculaneum papyri. PNAS 113(14), 3751-3754, 2016. https://doi.org/10.1073/pnas.1519958113
26. Ishaan Gulrajani, David Lopez-Paz. In Search of Lost Domain Generalization. arXiv:2007.01434 (ICLR 2021), 2020. https://arxiv.org/abs/2007.01434
27. Eric Arazo, Diego Ortego, Paul Albert, Noel E. O'Connor, Kevin McGuinness. Pseudo-Labeling and Confirmation Bias in Deep Semi-Supervised Learning. arXiv:1908.02983, 2019. https://arxiv.org/abs/1908.02983
28. Maithra Raghu, Chiyuan Zhang, Jon Kleinberg, Samy Bengio. Transfusion: Understanding Transfer Learning for Medical Imaging. arXiv:1902.07208 (NeurIPS 2019). https://arxiv.org/abs/1902.07208
29. Barret Zoph, Golnaz Ghiasi, Tsung-Yi Lin, Yin Cui, Hanxiao Liu, Ekin D. Cubuk et al. Rethinking Pre-training and Self-training. arXiv:2006.06882 (NeurIPS 2020). https://arxiv.org/abs/2006.06882
30. Tassilo Wald, Constantin Ulrich, Stanislav Lukyanenko, Andrei Goncharov, Alberto Paderno, Maximilian Miller et al. Revisiting MAE pre-training for 3D medical image segmentation. CVPR 2025 (arXiv:2410.23132), 2024. https://arxiv.org/abs/2410.23132
31. Zachary C. Lipton, Charles Elkan, Balakrishnan Narayanaswamy. Thresholding Classifiers to Maximize F1 Score. arXiv 1402.1892; Springer LNCS chapter, DOI 10.1007/978-3-662-44851-9_15, 2014. https://arxiv.org/abs/1402.1892
32. Divya Shanmugam, Davis Blalock, Guha Balakrishnan, John Guttag. Better Aggregation in Test-Time Augmentation. ICCV 2021 (arXiv:2011.11156), 2020. https://arxiv.org/abs/2011.11156
33. Nikita Moshkov, Botond Mathe, Attila Kertesz-Farkas, Reka Hollandi, Peter Horvath. Test-time augmentation for deep learning-based cell segmentation on microscopy images. Scientific Reports 10, 5068, 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7081314
34. Yannis Assael, Thea Sommerschield, Brendan Shillingford, Mahyar Bordbar, John Pavlopoulos, Marita Chatzipanagiotou et al. Restoring and attributing ancient texts using deep neural networks. Nature 603, 280-283, 2022. https://doi.org/10.1038/s41586-022-04448-z
35. Eric Cullhed. Instruct-Tuning Pretrained Causal Language Models for Ancient Greek Papyrology and Epigraphy. arXiv:2409.13870, 2024. https://arxiv.org/abs/2409.13870
36. Antonia Karamolegkou, Nicolas Angleraud, Benoît Sagot, Thibault Clérice. Reading or Guessing? Visual Grounding Failures of Vision-Language Models for OCR in Ancient Greek Editions. arXiv:2605.27750, 2026. https://arxiv.org/abs/2605.27750
38. Gene M. Amdahl. Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities. AFIPS Conference Proceedings 30 (reprinted in IEEE SSCS News, Summer 2007), 1967. https://www3.cs.stonybrook.edu/~rezaul/Spring-2019/CSE613/reading/Amdahl-1967.pdf
39. Alex Schlögl, Nora Hofer, Rainer Böhme. Causes and Effects of Unanticipated Numerical Deviations in Neural Network Inference Frameworks. NeurIPS 2023; doi 10.52202/075280-2446. https://papers.neurips.cc/paper_files/paper/2023/hash/af076c3bdbf935b81d808e37c5ede463-Abstract-Conference.html
40. praveenperera. inkrs: fast native inference for the Vesuvius Challenge's models, written in Rust. GitHub repository (created 13 November 2026); docs/WRITEUP.md, MODELS.md, FAST.md, COMPARISON.md. https://github.com/praveenperera/inkrs
41. Chongyu Qu, Ritchie Zhao, Ye Yu, Bin Liu, Tianyuan Yao, Junchao Zhu et al. MedPTQ: a practical pipeline for real post-training quantization in 3D medical image segmentation. Journal of Medical Imaging 13(1), 014006; doi 10.1117/1.JMI.13.1.014006; arXiv:2501.17343, 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC12912285/
42. Anne M. Scheel, Mitchell R. M. J. Schijen, Daniël Lakens. An Excess of Positive Results: Comparing the Standard Psychology Literature With Registered Reports. Advances in Methods and Practices in Psychological Science 4(2), 10.1177/25152459211007467, 2021. https://www.psychologicalscience.org/journals/ampps/25152459211007467/
43. Wen Siang Tan, Markus Wagner, Christoph Treude. Detecting Outdated Code Element References in Software Repository Documentation. arXiv:2212.01479 (Empirical Software Engineering, 10.1007/s10664-023-10397-6), 2022. https://arxiv.org/abs/2212.01479
44. Mosab Alfaqeeh, Omar Mohammed Horani, Mou'th Hourani, Hashem Alfaqeeh. Beyond fabrication: Misattributed numbers in papers written by AI research agents. arXiv preprint, 2026. https://arxiv.org/abs/2610.38691
45. Norbert L. Kerr. HARKing: Hypothesizing After the Results are Known. Personality and Social Psychology Review 2(3), 196-217, 10.1207/s15327957pspr0203_4, 1998. https://kar.kent.ac.uk/41330
46. Andrew Gelman, Eric Loken. The Statistical Crisis in Science. American Scientist 102(6), 460, 2014. https://www.americanscientist.org/node/3579
47. Mark Rubin. When Does HARKing Hurt? Identifying When Different Types of Undisclosed Post Hoc Hypothesizing Harm Scientific Progress. Review of General Psychology 21, 308-320, 2017. https://philarchive.org/archive/RUBWDH
48. colinrobinson-labs. SwitchBench-natural v1 and SwitchBench scorer kit 1.0.0. Public corpus, scoring code and evaluation protocol, 2026. https://github.com/colinrobinson-labs/scroll-audits/tree/db465df24eaba9372f106f81aaba27579e13307c
49. Sankur Kundu. Injection-recovery tests for Herculaneum ink detection. Software and notes, 2026. https://github.com/Shakhtar-Sankur/ink-sensitivity
50. Chase Hendrick and contributors. Scroll Text Reader. Software and documentation, 2026. https://github.com/ChaseHendrick/Scrolls/blob/main/docs/letter-reader.md

### Additional Data & Attribution References

- Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, and W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* arXiv:2304.02084. https://arxiv.org/abs/2304.02084
- Giorgio Angelotti, Stephen Parsons, Sean Johnson, Elian Rafael Dal Prà, Johannes Rudolph, Paul Tafforeau, Alessandro Mirone, Paul Henderson, Hendrik Schilling, Forrest McDonald, David Josey, Youssef Nader, C. Seth Parker, and W. Brent Seales. *Vesuvius Challenge – CT Scans of Herculaneum Papyri.* https://scrollprize.org/data (CC BY-NC 4.0).
