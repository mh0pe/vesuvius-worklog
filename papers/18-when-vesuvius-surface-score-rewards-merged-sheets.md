# When the published Vesuvius surface-scoring formula rewards merged sheets in synthetic masks

*Research preprint · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/18-when-vesuvius-surface-score-rewards-merged-sheets.tex) · [PDF](pdf/18-when-vesuvius-surface-score-rewards-merged-sheets.pdf)*

> **Public Preprint Scope Note:** This public preprint presents the complete mathematical and synthetic 2D (plus singleton-depth `1 × 96 × 96` host-package) surface-scoring evaluation across `132` separate-sheet and `132` spiral configurations, together with the independent simulated density-profile control. One embargoed measured-cube subsection from the internal manuscript has been omitted pending organizer publication clearance through 25 June 2027.

## Abstract

Surface-segmentation scores for carbonized papyri must distinguish recovered sheet material from erroneous bridges between neighbouring sheets. We independently implemented the Vesuvius Challenge’s published composite formula and measured the effect of filling gaps in synthetic cross-sections. For each geometry we tested 132 combinations of recall, noise and merge shape across 24 cases. In our implementation, a merge raised the mean score in 91 settings for separate sheets (95% resampling range 87–93) and 85 for spirals (73–99). Adding only false pixels raised the score in 101 and 106 settings, respectively. When we restored missing papyrus first, those counts fell to 29 and three. Every merge reduced the score on perfect masks. Applied to the same masks at singleton depth, the host’s public software rewarded full merges in 99 and 106 settings by default. It rewarded false pixels alone in 71 and 82 settings and in none after restoration. Added background enlarged the region used to average entropy. A filled gap could supply edges near a missed sheet. In a separate density-profile simulation, all 245 fits accepted on isolated sheets missed the middle sheet’s boundaries when the same observations were assigned to three touching layers.

**Keywords** · segmentation metrics, merged surfaces, synthetic masks, topology, benchmark validation

## 1. Introduction

To unroll a papyrus scroll from X-ray computed tomography (CT), a program must mark each sheet and keep neighbours apart. A merge can place disjoint layers on one unrolled surface. Training with the Dice overlap coefficient can produce such merges [1], because voxel overlap alone does not encode sheet identity. Guides warn about such mismatches [2, 3], and theory explains why weak detectors gain by marking more [4].

The contest host observes that Dice "can look great" when sheets are merged [5]. Its proposed score combines topology, surface overlap and variation of information (VOI) with the following weights.

score = 0.30 TopoScore + 0.35 SurfaceDice + 0.35 VOI score.

One participant withdrew an overlap-based claim because the measure ignored merges, and found that touching sheets fuse even in human labels [6]. Another reports that repairing merges does not move the contest score, whose VOI part rewards predicted mass [7]. We measured the conditions under which filling a gap raises the composite score and separated the contributions of recovered papyrus and incorrectly added background.

## 2. Data

**Synthetic masks.** Sections 4.1 to 4.4 use drawn cross-sections of a rolled sheet, 96 by 96 pixels, with no scan and no trained model. Sheets are 35 to 48 µm thick at 7.5 to 9 µm a pixel and fill 18 to 27% of the space between turns. A turn is one lap of the roll. Half the cases have a stretch where turns touch. In "separate sheets" the picture is a window away from the roll's centre, as in contest volumes; its true mask has a median of six pieces (3 to 10). In "spiral" it is a whole section.

Section 4.5 uses a separate simulation of density along a line normal to the sheet. It shares no masks with the score calculation. Nothing was tuned on any scroll.

## 3. Methods

**Score.** SurfaceDice is the share of edge pixels, both masks pooled, that lie within two pixels of the other's edge. The page's words, "average matches both ways", also allow the mean of the two masks' shares; section 4.4 gives both. VOI score = 1/(1 + 0.3 (S + M)). S is the split entropy (spread of predicted pieces within a true sheet) and M the merge entropy (spread of true sheets within a predicted piece), over pixels in either mask, with pieces joined across corners. (The page swaps the two names; the sum is the same.) TopoScore is an F1 value over topological features paired by Betti matching [9], weighted .34, .33 and .33 for pieces, holes and cavities. Flat sections have no cavities, so that weight drops out. Ties in matching are settled in the score's favour. The page does not name the base of the logarithm; we use 2. A second, separately written program gave the same three parts on 192 masks and the same counts in all cells of Table 1.

**Predictions.** From each turn we keep one arc of a set length, the nominal recall (11 steps, .05 to .8), in three settings. *Clean:* no cuts, no false blobs. *Middle:* 3.5 pieces and 12 false blobs a turn. *Noisy:* 6 pieces and 40 blobs. Blobs are 1 to 5 pixels wide. Cuts remove papyrus, so real recall can be below nominal (Table 2).

**Merge.** Inside a narrow or wide sector we fill everything across one or two turn spacings (four shapes). The filled region has a *right part*, true sheet that the prediction missed, and a *wrong part*, pixels outside every true sheet. A cell is one setting, one recall and one shape: 3 × 11 × 4 = 132.

**Counting.** We counted a cell as favouring the merge if the mean score change across its 24 cases was positive. We resampled the cases 4,000 times, repeating the cell count each time. Grid cells reuse the same cases and therefore cannot serve as independent observations.

**What was fixed, and when.** Score, masks, grid and the rule for a paid cell were written before the first run, on eight cases (27 December 2026, 23:50 UTC, file time), which gave 89 and 68 paid cells. The 24 fresh cases and the division into right and wrong part came after it. The ranges, the reverse order of the parts, the far pixels, the entropy calculation and the second reading of SurfaceDice were added last. All of these are descriptive.

**Host implementation.** We repeated the grid using the public Kaggle package cited by the contest [5]. We supplied each unaltered plane as a 1 × 96 × 96 array. The package weights surface elements by area and computes topology within subvolumes. We retained its default VOI coefficient of 1 and separately recombined the same components with the published coefficient of 0.3. In a sensitivity analysis with our original scoring program, we halved nominal sheet thickness at fixed pitch and retained the original seeds, tears and contact bands.

## 4. Results

### 4.1 Dice

In our older record of the same cells (August 2026, another generator, eight cases), merging raises Dice in 99 of 132 cells and fattening the mask in 88; splitting and thinning never do. The present generator gives 85 and 91 cells for merging (Table 1).

The reason is arithmetic. Added pixels raise Dice exactly when the share of right ones among them exceeds half the present Dice. So a poor prediction gains from almost any region with some papyrus, and the wrong part alone never raises Dice.

### 4.2 The contest score

**Table 1. Cells of 132 in which the mean score rises (95% range over cases).** "First" and "after" give the order in which the two parts of the filled region are added.

| What is added | Dice | SurfaceDice | VOI score | TopoScore | **Whole score** |
|---|---|---|---|---|---|
| *Separate sheets* | | | | | |
| Whole merge | 85 (79–86) | 88 (83–93) | 122 (122–124) | 27 (13–36) | **91 (87–93)** |
| Right part first | 132 (131–132) | 124 (122–128) | 100 (94–105) | 58 (53–77) | **131 (122–132)** |
| Wrong part after it | 0 | 0 | 120 (116–122) | 4 (0–33) | **29 (24–38)** |
| Wrong part first | 0 | 115 (114–117) | 124 (124–125) | 18 (5–30) | **101 (97–106)** |
| Wrong pixels over 3 pixels from any sheet, first | 0 | 44 (43–44) | 132 (132–132) | 32 (21–47) | **82 (74–85)** |
| *Spiral* | | | | | |
| Whole merge | 91 (83–102) | 104 (88–115) | 75 (59–99) | 0 (0–9) | **85 (73–99)** |
| Right part first | 132 (132–132) | 132 (132–132) | 34 (21–49) | 111 (87–121) | **132 (131–132)** |
| Wrong part after it | 0 | 0 | 106 (94–121) | 0 (0–7) | **3 (0–8)** |
| Wrong part first | 0 | 120 (114–124) | 124 (119–128) | 0 (0–6) | **106 (97–114)** |
| Wrong pixels over 3 pixels from any sheet, first | 0 | 36 (24–44) | 131 (129–132) | 38 (22–50) | **61 (47–71)** |

The whole score pays for merging about as often as Dice does; in 85 and 68 cells the gain exceeds two standard errors.

Adding the recovered papyrus alone increased the score in 131 and 132 cells. Adding the false pixels afterwards usually reduced it. When the order was reversed, the false pixels alone increased the score in 101 and 106 cells. Subsequent addition of the correct pixels then increased it in only four and one, respectively. Thus there is no order-independent attribution of the total gain to recovered papyrus.

On a perfect mask every merge lowers the score, by .125 to .249 with separate sheets and .138 to .227 on the spiral (eight cases).

**How the public implementation changed the result.** The host program at its default settings rewarded full merges in 99 of 132 separate-sheet cells (95% resampling range 90–101) and 106 spiral cells (101–114). With the published entropy coefficient of 0.3 the counts became 101 (94–104) and 108 (104–115). The order of additions mattered in both geometries. At the defaults the false part alone raised the score in 71 and 82 cells. After restoration of the true part it raised the mean in zero cells for either geometry. Thus both implementations rewarded many full merges, while the contribution assigned to a false bridge depended on the scoring procedure.

**Halving nominal sheet thickness.** With the original implementation, the number of cells favouring a full merge rose from 91 to 110 (95% resampling range 104–115) for separate sheets and from 85 to 113 (104–122) for spirals. False additions after correct ones raised the score in 92 and 55 cells, compared with 29 and three at the original thickness. The size of the effect depends on how much material a correct label occupies.

### 4.3 Dependence on recall and spurious components

**Table 2. The whole score by setting.** Real recall and mean change are for separate sheets at nominal recall .05, .35 and .8. At .00 the prediction is almost only false blobs.

| Setting | Real recall | Mean change from merging | Paid merges of 44, separate; spiral | Wrong part first, paid of 44, separate; spiral |
|---|---|---|---|---|
| Clean | .05, .35, .81 | +.019, −.044, −.135 | 10 (7–12); 8 (5–19) | 16 (12–19); 20 (13–28) |
| Middle | .00, .24, .64 | +.053, +.020, −.013 | 37 (35–37); 33 (24–38) | 41 (41–43); 42 (38–43) |
| Noisy | .00, .19, .57 | +.040, +.028, +.012 | 44 (44–44); 44 (40–44) | 44 (44–44); 44 (44–44) |

Averaged over settings, merging stops paying near a nominal recall of .35 with separate sheets (real recall about .26) and .3 on the spiral. Noise matters more: clean predictions lose by merging from a recall of about .15 to .2 upward; noisy ones gain at every recall tested.

### 4.4 Contributions of the score components

**VOI.** Entropies are averaged over the union of prediction and truth. Wrong pixels belong to no true sheet and mostly to one predicted piece, so they add little entropy but enlarge the union, by 57% (separate) and 33% (spiral). As a calculation we gave the wrong part, added after the right one, a label of its own that joins nothing. The VOI score then rises in 132 and 130 cells, by .063 and .038 on average. Joining takes back .031 and .025. Only in the noisy setting does joining itself pay, in all 44 cells of both sets.

**SurfaceDice.** A filled gap ends where the sheets begin. If those sheets were missed, the gap's edges count as their surfaces. Without the pixels near a sheet this part falls on average (−.030 and −.021), yet the whole score still rises in 82 and 61 cells, all but one in the middle and noisy settings.

**TopoScore** works against merging. Without it, the other two at equal weight pay in 112 cells in both sets.

**Other readings of the formula.** With natural logarithms 89 and 85 merges are paid. With VOI over the whole section, not the union the page names, 51 and 32 are, and the wrong part laid first in 79 and 76. With SurfaceDice as the mean of the two shares, merging pays in 76 (72 to 80) and 72 (59 to 80) cells: none of them clean, 36 and 33 in the middle setting, 40 and 39 in the noisy one. The wrong part then pays in 92 and 90 cells laid first, and in 10 and 0 laid after the right part. Joining pieces along edges only in TopoScore leaves the merge counts at 91 and 85; the wrong part after the right one then pays in 42 and 3.

### 4.5 When the same density admits a merge

A separate synthetic control asks what information the scan would need to distinguish the sheets. For each of 256 simulated profiles through an isolated sheet, a program fitted the two blurred boundaries and checked their contrast against a blank. It accepted 245 profiles. Both fitted boundaries lay within one voxel of the true boundaries in every accepted case. The same samples were then given a second physical interpretation. Three sheets of identical density touch, with no drop in the profile at their two internal interfaces. The target is the middle sheet.

Every one of the 245 fits still passed, and none placed both boundaries of that sheet within one voxel. Supplying exclusion bands around the two neighbouring sheet centres caused the fit to reject all 245. This isolates an ambiguity in the observations themselves. A synthetic benchmark that stores separate sheet identities can measure a merge even when brightness gives the model no way to locate the internal interfaces. No contest score was calculated on these profiles, and they give no rate of such contacts in real rolls.

## 5. Negative results and sources of error

- An older rule of ours demanded that a score fall under every listed change. It was withdrawn the same day, because recovered papyrus should raise a score. We use no verdict that rested on it.
- Our notes said that the other parts mostly cancel the reward for the wrong part. That holds in one order only (29 and 3 cells against 101 and 106).
- Eight cases were too few on the spiral: 68 paid cells, against 85 with 24 fresh ones.

## 6. Limitations

1. **Scoring implementation.** Table 1 uses our interpretation of the published rule. The host comparison uses its public release. The deployed evaluator and its configuration have not been independently verified.
2. **Geometry.** A singleton depth preserves the synthetic arrays but changes the meaning of a three-dimensional surface.
3. **The count depends on the grid.** The cell count depends on the synthetic geometry and the way recall is set, and does not estimate how often a deployed model merges sheets.
4. **One kind of merge,** at one place, whose edges follow the sheets exactly. That helps SurfaceDice; the far pixels show the effect without it.
5. **Label type.** The thinner-sheet control varies nominal thickness. It does not reproduce the full distribution of manual boundaries.

## 7. Discussion

The host's warning about Dice is right [5], and on good masks its own score punishes merges. In noisy synthetic masks the composite score can also rise after a merge. We agree with the report that the VOI part rewards predicted mass [7], and add a mechanism.

For neuron tracing, reading the two halves of VOI apart was recommended [10]. Adding them lets a drop in splits pay for a merge. A connectomics contest also found its score at fault, being too sensitive to border width [11], and the choice of measure changes the ranking of topology-aware methods [12]. Where touching objects must stay apart, one answer is to predict links between voxels, not a mask [13].

For the broken or noisy synthetic predictions tested here, an increase in the composite score alone could not distinguish recovery of a sheet from an erroneous bridge. We suggest printing recall, false pieces, and split and merge entropy separately, as was also proposed in [7], with merges counted on sheet-by-sheet labels.

## 8. Conclusions

In this implementation of the published formula, the effect of filling a gap depended on the initial prediction and on the order in which true and false voxels were added. The score penalized every merge on a perfect mask, yet rewarded many merges on noisy masks. Interpreting a score increase as evidence of better separation requires a direct count of merged sheets. The host implementation confirmed the effect on the synthetic masks.

## 9. Contributions and acknowledgements

Artificial intelligence agents under the direction of the project lead did the work: an early team the Dice record (August 2026), a checking agent our version of the score (27 December), the writing agent the synthetic tests added last, and another agent the second program (28 December). The contest formula is by the Vesuvius Challenge and Kaggle [5]; the public metric implementation is distributed as Kaggle dataset `vesuvius-metric-resources`. Software: NumPy, SciPy.

## 10. Data and code availability

**Public specification, datasets, and code:**
- Published Kaggle Vesuvius Challenge - Surface Detection metric specification and host metric package (`vesuvius-metric-resources`) [5]: [Kaggle competition overview](https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/overview).
- Surface cut-and-rejoin geometry utilities and code: [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin).
- Public changelog and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Underlying open CT dataset collection: [Vesuvius Challenge - CT Scans of Herculaneum Papyri](https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/) [8] (**CC BY-NC 4.0**).

**Note on exclusions and scope:** This public preprint includes only the mathematical analysis, synthetic `96 × 96` cross-section experiments (including singleton-depth host-package runs and the halved-thickness sensitivity test), and the independent simulated density-profile control. No scan volumes, label cubes, or private repository records are included; one embargoed measured-cube subsection from the internal draft has been omitted pending organizer publication clearance through 25 June 2027.

**Data attribution & license:** Scroll-derived data and competition context follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [14].

## References

1. Nicolas Klenert, Finn Schwoerer, Noushin Hajarolasvadi, Siloe Bournez, Tobias Arlt, Heinz-Eberhard Mahnke et al. (2025). Improving the Identification of Layers in 3D Images of Ancient Papyrus using Artificial Neural Networks. WACV 2025 Workshops (VisionDocs). https://openaccess.thecvf.com/content/WACV2025W/VISIONDOCS/papers/Klenert_Improving_the_Identification_of_Layers_in_3D_Images_of_Ancient_WACVW_2025_paper.pdf
2. Annika Reinke, Minu D. Tizabi, Michael Baumgartner, Matthias Eisenmann, Doreen Heckmann-Noetzel, Ali Emre Kavur et al. (2024). Understanding metric-related pitfalls in image analysis validation. Nature Methods. https://doi.org/10.1038/s41592-023-02150-0
3. Lena Maier-Hein, Annika Reinke, Patrick Godau et al. (2024). Metrics reloaded: recommendations for image analysis validation. Nature Methods 21(2), 195-212. https://doi.org/10.1038/s41592-023-02151-z
4. Zachary C. Lipton, Charles Elkan, Balakrishnan Narayanaswamy (2014). Thresholding Classifiers to Maximize F1 Score. arXiv:1402.1892. https://arxiv.org/abs/1402.1892
5. Vesuvius Challenge and Kaggle (2025). Vesuvius Challenge - Surface Detection: overview, data description and metric summary. Kaggle competition, 13 November 2025 to 27 February 2026. https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection/overview
6. ciscoriordan (2026). mednext-vs-umamba-scroll: benchmark on Dataset059 and seven Scroll 1 instance-label cubes. Software and data, GitHub (re-score of 23 May 2026). https://github.com/ciscoriordan/mednext-vs-umamba-scroll
7. Jinho Jeong (2026). Geometry-stratified diagnostic of surface models in compressed regions. Software and report, GitHub (villa issue 191), 10 to 26 July 2026, MIT. https://github.com/ScrollPrize/villa/issues/191
8. Vesuvius Challenge (2026). Vesuvius Challenge - CT Scans of Herculaneum Papyri. Data, Registry of Open Data on AWS, CC BY-NC 4.0. https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
9. Nico Stucki, Vincent Buergin, Johannes C. Paetzold, Ulrich Bauer (2024). Efficient Betti Matching Enables Topology-Aware 3D Segmentation via Persistent Homology. arXiv:2407.04683. https://arxiv.org/abs/2407.04683
10. Juan Nunez-Iglesias, Ryan Kennedy, Toufiq Parag, Jianbo Shi, Dmitri B. Chklovskii (2013). Machine Learning of Hierarchical Clustering to Segment 2D and 3D Images. PLoS ONE. https://doi.org/10.1371/journal.pone.0071715
11. Ignacio Arganda-Carreras, Srinivas C. Turaga, Daniel R. Berger, Dan Ciresan, Alessandro Giusti, Luca M. Gambardella et al. (2015). Crowdsourcing the creation of image segmentation algorithms for connectomics. Frontiers in Neuroanatomy 9, 142. https://doi.org/10.3389/fnana.2015.00142
12. Alexander H. Berger, Laurin Lux, Alexander Weers, Martin Menten, Daniel Rueckert, Johannes C. Paetzold (2024). Pitfalls of topology-aware image segmentation. arXiv:2412.14619 (IPMI 2025). https://arxiv.org/abs/2412.14619
13. Jan Funke, Fabian Tschopp, William Grisaitis, Arlo Sheridan, Chandan Singh, Stephan Saalfeld et al. (2018). Large Scale Image Segmentation with Structured Loss Based Deep Learning for Connectome Reconstruction. IEEE Transactions on Pattern Analysis and Machine Intelligence. https://doi.org/10.1109/tpami.2018.2835450
14. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales (2023). EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
