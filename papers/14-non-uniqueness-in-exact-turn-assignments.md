# Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/14-non-uniqueness-in-exact-turn-assignments.tex) · [PDF](pdf/14-non-uniqueness-in-exact-turn-assignments.pdf)*

## Abstract

Exact optimization of turn numbers for papyrus patches can leave several physically different assignments with the same objective value. We quantified this ambiguity for three stored HerculeX problems from two Herculaneum scrolls, including a smaller problem nested in a larger slab. An independently implemented flow certificate verified each optimum. Relative to a reference group in the largest connected component, 248 of 26,414 patches, 1,855 of 219,739 patches and 7,566 of 789,607 patches could take another turn at equal cost. Allowing the cost of violating one median-weight constraint by one turn raised the proportion that could move individually to 21–27%. A shorter search found the same minimum with 0.65–0.92% of patches assigned different turns. A separate implementation accelerated the processor tracing stage 1.7–2.3-fold with byte-identical output, chiefly by accelerating the surface search. The available catalogue associations on PHerc. 1451 provide no independently labelled wrong-sheet alternative for a physical comparison. The results quantify uncertainty in the specified objective and establish numerical reproducibility. Which of the equally optimal assignments follows the papyrus remains unknown.

**Keywords** · combinatorial optimisation, identifiability, network simplex, papyrus, virtual unwrapping

## 1. Introduction

A Herculaneum roll is a papyrus sheet wound into many turns and carbonized. To unwrap it from X-ray computed tomography (CT), every traced piece of sheet needs the right turn. Pieces that jump to a neighbouring sheet are named as a main geometric bottleneck of a recent complete unwrapping [1].

Giving whole turns to pieces from noisy local evidence is a known problem. In satellite radar the same task, called phase unwrapping, was cast as a minimum cost flow [2] and as a series of minimum cuts [3]. The general form, convex costs on differences of whole numbers, has exact algorithms [4], one of them built on cuts [5]. Repeated best cuts reach a lowest answer nearest to the start [6]. Keeping flow between related cuts is known too, for changing cut problems [7] and for this very problem [8]. Our contribution is an empirical analysis of ambiguity and runtime for the scroll tracer.

Several scroll tools now solve this problem exactly: HerculeX [9], a tool for surface tracks [10], one for overlapping patches [11] and one for turn constraints [12]. One author warns that an exact optimum is only an estimate [11], another that internal consistency is not correctness [12].

All minimum cuts of a network can be obtained from one maximum flow [13], and the extra cost of forcing a node to another value can be computed [14]. A radar study noted non-uniqueness without measuring its prevalence [15]. We quantified exact and near ties on saved papyrus problems, then examined whether changing the search order moved the affected patches or altered the exported surfaces.

## 2. Data

A *turn* is one winding of the sheet. A *surface prediction* is a trained model's map of where sheet surfaces lie in the scan. HerculeX cuts the predicted surfaces into small *patches*. A *slab* is a stack of 768 slices of a scan, a *block* a box of 512 x 1,400 x 1,400 voxels.

**Table 1. Scans and what they were used for**

| Scroll | Scan | Traced at | Used for |
|---|---|---|---|
| PHerc. 1299 | 2.399 µm, 78 keV | 9.6 µm | solver built on it; ties; timing of a slab and a block |
| PHerc. 841 | 9.366 µm, 113 keV | 9.366 µm | solver built on it; ties (a dense slab) |
| PHerc. 332 | 2.399 µm, 78 keV | 9.6 µm | timing only: two slabs, one block |
| PHerc. 1203 | 9.362 µm, 113 keV | 9.362 µm | timing only: one block |

The scans and surface predictions are the open data of the Vesuvius Challenge. No label or ink map enters the three saved problems.

**The three problems** were written out by HerculeX right before it solves them. The small one is a part of the slab of PHerc. 1299, so the two are not independent.

**The tracer** is HerculeX by Adam Betka (MIT licence) [9]. The processor patch was timed against commit `c1fe85f` of 22 December 2026. The saved problems, the first tests of the solver and the graphics card tests use commit `d1d5c6cf`. The tracer changes quickly, and its page names a parametric cut and a network simplex among its solvers [9]. For a saved problem the lowest cost and the ties do not depend on the solver, but the times do.

## 3. Methods

**Turn-assignment objective.** Each patch *i* receives an integer turn *x_i*. A constraint specifies an expected difference *k* from patch *p* to patch *q*. Write the residual as *r = x_q − x_p − k*. Its penalty is *a r* for a positive residual, *−b r* for a negative residual and zero otherwise. Constraints within a surface usually have *k = 0* and equal directional weights. Rays between neighbouring surfaces usually have *k* equal to 1 or −1 and unequal weights. Weights range from 1 to 2,842, and the objective is the sum of the penalties. Since adding a common integer to all turns preserves the objective, we assess assignments relative to a reference group in the largest connected component.

**The tracer's search.** HerculeX starts from zero and moves sets of patches by 32, 16, 8, 4, 2 and 1 turns, up and down, each set found by a minimum cut. It then solves eight *trial problems* with randomly changed costs and joins two patches only if enough trials agree (at least 6 of 8 [9]).

**Independent cut solver.** We also implemented the subset moves with incremental breadth-first search (IBFS) [17, 20]. At each step size we formed a new graph for every move, solved the cut and checked its predicted cost change against the full original objective. A downward move is equivalent to the complementary upward move up to a common shift. We stopped at the first non-improving cut at each step size. The runs used the implementation by Haim Kaplan and Sagi Hed with modifications by Hossam Isack and Karin Ng.

**The faster solver.** It makes the same moves but keeps one flow through all cuts, halves the flow when the step halves, keeps distance labels where they still hold, uses 16-wide instructions where the processor has them, and ties patches that no cut can part. The set moved at each step does not depend on which maximum flow is found, so the answer can be compared byte for byte. The solver checks each cut and proves the final answer term by term. If a check fails, HerculeX's own solver does the work. The timed patch also speeds up another stage, the search for sheets in the prediction.

**Proof from outside.** We wrote a separate program that shares no code with either solver. An answer is optimal if and only if a flow exists that is balanced at every patch, stands at *a* on terms with *r* above zero and at *-b* on terms below zero, and lies between them on terms that are met. We built that network from the raw problem and answer and solved it with SciPy 1.18.1 (maximum flow).

**Exact ties.** We formed the residual network of the certifying flow. Mutually reachable patches have the same relative turn in every minimizer. We call the largest such group within the largest connected component the *core*. A patch in that component is *open* if its turn relative to the core differs between minimizers. Shortest paths through the residual constraints give the attainable range at each open patch. We verified its extremes by independently evaluating the assignments that simultaneously put all open patches at their upper and lower limits.

**Near ties.** We computed the cheaper cost of increasing or decreasing each patch’s turn by one while leaving all other patches fixed. This gives an exact count for individual moves and a lower bound when groups of patches may move together. For random samples of patches, we also used minimum cuts to compute the lowest cost of changing each turn relative to a reference patch, along with the smallest set that had to move with it. We chose the most strongly constrained of two to seven candidate reference patches. A reference outside the largest strongly connected group would change the interpretation of the count. We checked the cost of each move against the original constraints.

**Shortened search.** The project's own graphics card tracer uses a shorter order of cuts: it leaves out step 2, makes at most four cuts at each larger step, and solves four trial problems. An artificial intelligence (AI) agent replayed this order on the three problems and in three traced blocks and compared turns after removing the common shift.

**Timing.** Old and new programs ran in turn on the same machine, with the order swapped every round. All files were compared by SHA-256; only the run's own clock was left out. Machine A: 4 cores of a 2.1 GHz Intel Xeon with AVX-512. Machine B: 4 cores (8 threads) of an AMD EPYC 7B12 without AVX-512. The card tests ran on a Tesla T4 with two processor threads.

**Pass marks.** Equal bytes were required before any run. No mark was set for speed, for the share of open patches or for the shortened search. The shortened search was already in use when it was tested; the reason for accepting it is not on record. The near-tie test was added on 28 December, after the shares of exact ties were known.

## 4. Results

### 4.1 Independent optimality certificate

The required flow exists in full on all three problems, so the costs 1,528,443, 20,228,206 and 59,758,650 are the lowest possible. OR-Tools, a published solver of another kind, had found the same cost on the middle problem in 105 s†.

† marks a figure that rests on a written report alone. All others were read in raw files or counted again.

As a separate baseline, we passed the saved graph to the LEMON network-simplex implementation on one processor core. Each directed constraint became a bounded arc with the original target offset as its cost. For the smallest graph, with 28,613 vertices and 112,771 constraints, the negative circulation cost and the original objective evaluated at the returned node potentials both equalled 1,528,443. The solver took 6.66 seconds after graph construction, in a single run. This timing and the earlier HerculeX timings were collected in different sessions. A medium-graph attempt was stopped without a solution after 1,790 user CPU seconds, and a separately bounded dense-graph attempt stopped after 47 user CPU seconds during a shared-core run. Neither is a time to solution.

The independent IBFS implementation reached the certified minimum on the small graph in 92 cuts (1,528,443) and on the medium graph in 127 cuts (20,228,206). Both counts include the terminal test at each step size. In single runs with concurrent processor use, elapsed times were 56.1 and 1,030.6 seconds, respectively. These timings include graph construction for every cut and independent checks of the cost changes. They cannot be used to estimate a speed ratio against the earlier experiments. The dense graph has no completed IBFS result.

### 4.2 Patches with multiple optimal turn assignments

**Table 2. Open patches at the lowest cost (exact counts, not samples)**

| | PHerc. 1299, small part | PHerc. 1299, slab | PHerc. 841, dense slab |
|---|---|---|---|
| Patches; terms | 28,613; 112,771 | 231,702; 1,078,279 | 824,507; 3,811,205 |
| Terms met by the best answer | 82.4% | 83.2% | 83.4% |
| Patches in the largest part | 26,414 | 219,739 | 789,607 |
| **Open patches** | **248 (.94%, 1 in 107)** | **1,855 (.84%, 1 in 118)** | **7,566 (.96%, 1 in 104)** |
| Open groups; of one patch | 218; 197 | 1,165; 1,036 | 5,426; 4,736 |
| Largest open group | 6 | 206 | 345 |
| Open patches with exactly two possible turns | 226 | 1,668 | 6,323 |
| Widest range of turns | 25 | 24 | 31 |
| Terms at an open patch; at a core patch (median) | 2; 9 | 2; 11 | 2; 11 |
| Summed costs there (median) | 12; 2,560 | 24; 5,455 | 12; 5,090 |

The unit is the patch. These are complete counts, so they have no sampling range. They cannot show how much other slabs and scrolls differ. The middle count equals the one that the solver's authors found with their own program†.

- **Open patches are weakly held.** Half of them have at most two terms, and their summed costs are over 200 times lower than in the core.
- **Most have one alternative.** Between 84 and 91% of open patches have exactly two possible turns.
- **Moving all of them at once keeps the cost.** The answers with every open patch as high, or as low, as it can go have exactly the lowest cost.
- **Patches outside the largest part are a separate gap.** No term links them to it, so their turn against it is not fixed at all: 2,199 (7.7%), 11,963 (5.2%) and 34,900 (4.2%).

### 4.3 Sensitivity to increases in objective value

**Table 3. Share of patches in the largest part that can take another turn for a small extra cost**

| Extra cost at most | PHerc. 1299, small part | PHerc. 1299, slab | PHerc. 841, dense slab |
|---|---|---|---|
| **(a) Moved alone, every patch:** 0 | .7% | .5% | .6% |
| 8 | 8.7% | 5.6% | 6.8% |
| 64 | 23.6% | 15.9% | 18.9% |
| 128 | 30.2% | 20.9% | 24.6% |
| **(b) Moved with others, random patches** | 400 drawn | 400 drawn | 399 drawn |
| 8 | 28.2% (24 to 33%) | 7.0% (5 to 10%) | 10.0% (7 to 13%) |
| 64 | 44.5% (40 to 49%) | 21.0% (17 to 25%) | 23.1% (19 to 27%) |
| 128 | 50.8% (46 to 56%) | 28.2% (24 to 33%) | 27.3% (23 to 32%) |

Ranges are 95% (Wilson) over the drawn patches; they do not cover other slabs. For scale, breaking a term by one turn costs 93, 129 and 113 in the median on the three problems (both directions pooled). At exactly these costs 27.0, 21.0 and 23.5% of patches can move alone. The whole cost is 1.5 to 60 million.

**Near-optimal changes in connected groups.** In the small part 3,680 patches (14%) shift by a whole turn together for an extra cost of 4. (Seen from inside that group, nearly nine in ten drawn patches would count as movable.) In the dense slab of PHerc. 841 2,105 patches move together for 1, the smallest extra cost possible, and in the slab of PHerc. 1299 2,947 for 58. The small part was cut out of its surroundings, which may loosen it. A patch that is fixed at the lowest cost is therefore not always well supported. We did not test whether HerculeX's trial problems catch these groups. We chose the steps of 8, 64 and 128 for display, after seeing the exact ties.

### 4.4 Effect of search order on the selected optimum

**Table 4. The shortened order against the full one, same lowest cost each time**

| Problem | Cuts, full and short | On another turn | Share of largest part | As a share of the open patches |
|---|---|---|---|---|
| 1299, small part | 97, 49 | 173 | .65% | 70% |
| 1299, slab | 126, 72 | 1,823 | .83% | 98% |
| 841, dense slab | 185, 118 | 7,252 | .92% | 96% |

Every patch that moved must be an open one, since both answers are optimal. On the slabs the shortened order moved nearly all of them. Most moved by one turn (160, 1,659 and 6,106); the largest gap was 18 turns. So the order of cuts, a detail of the program, decides the turn of most open patches.

**Table 5. The same comparison in traced blocks (points on the sheets)**

| Block | Points | On another turn | Of those, on sheets that are kept | In another piece, 4 trials | In another piece, 8 trials |
|---|---|---|---|---|---|
| PHerc. 1299 | 820,290 | 5,540 (.68%) | 3 | 13,635 (1.8%) | 2 |
| PHerc. 332 | 1,204,668 | 646 (.05%) | 5 | 15,412 (1.3%) | 3 |
| PHerc. 1203 | 1,300,581 | 3,102 (.24%) | 13 | 32,370 (2.7%) | 12 |

In these blocks, nearly all points whose turn assignments differed were on components excluded from the final output. The number of trial problems matters more for the final sheets: with four instead of eight, 1.3 to 2.7% of points end in another piece; with eight, at most 12 points do, and at most 334 enter or leave a piece.

**Can an ambiguous patch be located in the scan?** We compared the original PHerc. 1299 slab graph with the independently archived point cloud from the same slab. The graph had 231,702 patch vertices in 7,864 connected components, counting isolated vertices. The exported point cloud contained 3,299,200 surface samples. Its field named `patch` took only 7,864 distinct values. Mapping these values to graph vertices gave exactly one identifier in each component. The largest component contained 219,739 vertices, yet the corresponding identifier covered 3,264,663 surface samples spanning 72 turn numbers.

The tracer writes the component representative over each patch identifier immediately before saving the point cloud [9]. This explains the agreement at the component level and the loss of spatial resolution within each component. Assigning all those samples to the representative patch would therefore give a misleading estimate of the area affected by a tie. A physical comparison requires preserving the original patch index for each sample before export.

### 4.5 Runtime with byte-identical outputs

**Table 6. The tracing step on processors, means in seconds**

| Input | Machine | Rounds | HerculeX | Patched | Times faster (range over rounds) | Main solve alone |
|---|---|---|---|---|---|---|
| 1299, slab | A | 3 | 366.0 | 190.7 | 1.92 (1.87 to 1.98) | 39.8 to 7.7 |
| 1299, slab, every sheet written | A | 2 | 354.3 | 203.9 | 1.74 (1.71 to 1.76) | 36.1 to 8.6 |
| 332, first slab | B | 2 | 292.9 | 129.0 | 2.27 (2.24 to 2.30) | 33.3 to 6.5 |
| 332, next slab | B | 1 | 304.7 | 143.0 | 2.13 | 38.6 to 8.8 |
| 332, first slab, every sheet written | B | 1 | 301.2 | 153.9 | 1.96 | 31.7 to 6.6 |
| Blocks of 1299, 332, 1203, six settings | A | 2 each | 74.0 to 105.2 | 40.7 to 55.5 | 1.73 to 1.91 (1.69 to 2.08) | 7.6 to 10.4, now .9 to 1.9 |
| 332, both slabs joined | B | 2 | 331.0 | 327.4 | 1.01 | |

- **Same files.** All 46 runs, 41,128 files over old and new together, gave the same hashes. Runs on one input are repeats, not independent samples.
- **Most of the gain is not the solver's.** The sheet search brings 71 to 78% of the time saved, the main solve 14 to 21%. The eight trial solves use the new solver too, but were not timed apart (they lie in the remaining 3 to 11%). By subtraction, the main solve alone would make the step 1.07 to 1.11 times faster, and everything outside the sheet search at most 1.16 times.
- **The solve itself** is 4.2 to 8.8 times faster. On one core the slab of PHerc. 1299 took 43.5 s before and 7.2 s after (one run). On the dense slab of PHerc. 841 the new solver took 40 to 55 s, the old one 238 s alone and 413 s beside other work.
- **The whole job gains less.** Two slabs traced and joined take 929 and 599 s, 1.55 times faster.

**Table 7. On a graphics card (Tesla T4), same bytes, means in seconds**

| | Rounds | HerculeX | Project's card solver, exact order | Times faster |
|---|---|---|---|---|
| Turn numbers, 1299 small part | 3 | 4.67 | 1.54 | 3.0 |
| Turn numbers, 1299 slab | 3 | 29.4 | 8.68 | 3.4 |
| Turn numbers, 841 dense slab | 2 | 132.1 | 34.7 | 3.8 |
| Whole block, 1299 | 2 | 31.0 | 19.7 | 1.6 |
| Whole block, 332 | 2 | 47.0 | 35.4 | 1.3 |
| Whole block, 1203 | 2 | 47.7 | 33.5 | 1.4 |

The card solver also keeps its flow while it moves by single turns. On this small card it is about level with one processor core running the new solver on the two large problems, slower on the small one (1.54 against .32 s). In its shortened order it is 7.6 to 8.8 times faster than HerculeX on the three problems, at the cost of the changes in Tables 4 and 5.

At the time of the follow-up check, the public HerculeX head remained `c1fe85f`, the revision used for the archived block comparison. We rebuilt both versions and repeated the full trace and mesh export on the original PHerc. 1299 block with one thread. In a single paired round the original took 200.79 seconds and the patch took 113.19 seconds (1.77 times faster). Recorded peak memory was 2.36 and 2.19 GB, respectively. All 1,160 output files agreed under the original comparison, which normalizes elapsed-time metadata, and the aggregate hash prefix matched the historical result. The original ran first. These two times describe this one block and run order. A separate small-graph check reproduced the archived turn array byte for byte with both versions.

We tested the same PHerc. 1299 graph on an Apple ARM64 processor with Apple Clang 21 and on x86-64 with GCC 14.2. We compiled the archived solver harness without OpenMP and ran the original solver, the patched solver with one thread and the patch with its wide instructions disabled. Each run reached 1,528,443 in 97 cuts and reproduced all 28,613 archived turn values byte for byte. Both patched settings use the same scalar implementation on ARM64. The test therefore checks portability of the saved-graph calculation, with two distinct solver paths on ARM64.

## 5. Negative results and sources of error

- **Search trees kept between cuts** gave the same answer in 83 s† against 7 s for the final solver on the slab of PHerc. 1299. Taking the highest or lowest patch first needed 36 s†.
- **Several cores on one problem** help little: four threads took 4.7 s against 6.7 to 7.5 s on the slab.
- **An early version had a rare error** in a rule that gives up on far patches. It showed in one setting of about 30 runs†. The built-in checks were added to catch this kind of fault, and a fault planted on purpose was caught†.
- **Starting with single turns** also reaches the lowest cost sooner, 4 instead of 7 s†, with 1,822† patches on another turn.
- **Withdrawn:** an earlier statement of this project that a card is the wrong place for the solver. It held for the public card solver of that day, not for the one in Table 7.
- **Cutting weak links does not mend a trace.** On a slab of PHerc. 814, traced steps across links of low cost changed sheet about ten times as often as others†, but they were .7% of all steps†. Cutting them lowered sheet changes only from 2.21 to 2.00 in 100 steps†. About nine in ten sheet changes crossed links that the tracer holds strong†.

## 6. Limitations

1. **Physical validation.** No open patch was compared with a hand-made surface. We do not know whether any order of cuts tends to pick the right turn.
2. **Two scrolls, one tracer, one surface prediction.** The shares agree (.84 to .96%) and do not depend on the solver, but other scrolls, costs or predictions may give other shares.
3. **Neither measure is a probability.** Exact ties depend on whole-number costs, and the costs are the tracer's own weights, not chances of being wrong.
4. **A patch is not an area.** The saved problems do not hold patch sizes. In the traced blocks the patches that moved held .05 to .68% of the points.
5. **External solver comparison.** The direct comparison with the LEMON network simplex covers the smallest saved problem. The independent IBFS comparison [16, 17, 20] also covers the medium graph. Neither comparison supplies matched timings across all three graphs.
6. **Few rounds,** one to three a line, on shared machines. We give ranges over rounds and no confidence ranges.
7. **Transfer.** Equal bytes and the gain in speed held on PHerc. 332 and 1203, which the solver was not built on. The shares of open patches were not counted on any scroll beyond the two above.
8. **Portability and independence.** The internal ARM64 check covers one small graph. We have yet to test the full tracer on ARM64, use more than eight threads, process a whole scroll or obtain an independent repeat outside the project.
9. The random test problems (127 in the kept log, 988† in an earlier report) come from one generator written by the solver's author.

## 7. Discussion

Repeated cuts for this problem are from [3]. Kolmogorov and Shioura keep the flow variables between its cuts [8]; our solver is an engineering variant for one tracer.

Undecided nodes are read from one flow, as Picard and Queyranne describe for cuts [13]. The near-tie cost is a min-marginal in the sense of Kohli and Torr [14]. What we add is the measured size of both on real scroll problems. In radar, ties were noted without a figure [15], and the question of how far costs may change before the answer does has been studied [18]. Methods for finding minimum cuts that differ as much as possible exist [19]; they could show a reader several answers.

HerculeX already guards against weak evidence by joining patches only where most of its trial problems agree [9]. Our Table 5 supports that design: with eight trials, the choice among tied answers hardly touches the sheets that are kept.

A later check asked whether public patch metadata could supply the missing physical comparison. Keeping only links with both ends among 120 eligible development patches of PHerc. 1451 left 133 of 207 catalogue associations. They joined 100 patches into 34 groups, with 20 patches isolated. The catalogue offered positive associations and no independently marked switch onto a neighbouring sheet. Such links could identify places to trace by hand, but they give no wrong-turn rate for an optimal solution. The audit used another scroll and did not solve a turn-numbering problem or label the open patches in Table 2.

A tracer that solves this problem exactly could write out which turns are open, since its flow already holds the answer. A comparison of two tracers should list differences on open patches apart from the rest.

## 8. Conclusions

The optimum of the specified objective is certified for all three saved problems. Approximately 1% of patches in their largest connected components have a different turn in another optimum, while a penalty comparable to one median-weight constraint allows at least one fifth to change. These counts describe ambiguity in the chosen constraints. Comparing the alternative turns against independently traced surfaces is necessary to determine whether either search order improves physical accuracy.

## 9. Contributions and acknowledgements

AI agents under the direction of the project lead did the work. One group built the processor solver, saved the problems and made the timings and the test of the shortened order (24 to 27 December 2026). A second group and the project lead made the card solver and its shortened order. A separate check wrote the outside proof, and this draft added the ranges and near ties. No person has checked the code or the results.

Upstream: HerculeX by Adam Betka (MIT), which holds most of the method around the solver; its author has not reviewed this work. Scans and surface predictions by the Vesuvius Challenge (CC BY-NC 4.0).

## Data and code availability

**Public code and benchmarks:**
- Two-trace layer-switch cutting/joining, `turn_placement`, `sheet_identity`, and `geometry_qa` solvers evaluated against [ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K): [mh0pe/cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) (MIT).
- Portable C/OpenMP neighbor lookup and FP64 sampling kernels: [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (MIT).
- Upstream public tracer: [HerculeX](https://github.com/adambetka2/HerculeX) by Adam Betka (MIT).
- Public changelog and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).

**Limitations on redistributed artifacts:** The standalone `faster-herculex` CPU patch and experimental GPU turn-solver package remain staged separately pending a future release round (with **CC BY-NC 4.0** applying to any saved scroll-derived puzzle arrays). External benchmark graph exports and full solver logs are retained offline.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. 2026. Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (v2, 23 Nov 2026). https://arxiv.org/abs/2606.29085
2. Mario Costantini. 1998. A novel phase unwrapping method based on network programming. IEEE Transactions on Geoscience and Remote Sensing 36(3), 813-821. https://ieeexplore.ieee.org/document/673674
3. Jose M. Bioucas-Dias, Goncalo Valadao. 2007. Phase Unwrapping via Graph Cuts. IEEE Transactions on Image Processing 16(3), 698-709. https://doi.org/10.1109/tip.2006.888351
4. Ravindra K. Ahuja, Dorit S. Hochbaum, James B. Orlin. 2003. Solving the Convex Cost Integer Dual Network Flow Problem. Management Science 49(7), 950-964. https://doi.org/10.1287/mnsc.49.7.950.16384
5. Ravindra K. Ahuja, Dorit S. Hochbaum, James B. Orlin. 2004. A Cut-Based Algorithm for the Nonlinear Dual of the Minimum Cost Network Flow Problem. Algorithmica 39, 189-208. https://doi.org/10.1007/s00453-004-1085-2
6. Kazuo Murota, Akiyoshi Shioura. 2014. Exact Bounds for Steepest Descent Algorithms of L-convex Function Minimization. Operations Research Letters 42, 361-366. http://www.shioura-lab.iee.e.titech.ac.jp/shioura/papers/ORL2014.pdf
7. Pushmeet Kohli, Philip H. S. Torr. 2007. Dynamic Graph Cuts for Efficient Inference in Markov Random Fields. IEEE TPAMI 29(12), 2079-2088. https://doi.org/10.1109/tpami.2007.1128
8. Vladimir Kolmogorov, Akiyoshi Shioura. 2009. New algorithms for convex cost tension problem with application to computer vision. Discrete Optimization 6(4), 378-393. https://doi.org/10.1016/j.disopt.2009.04.006
9. Adam Betka. 2026. HerculeX: virtual unwrapping of Herculaneum scrolls from X-ray CT. GitHub repository (MIT). https://github.com/adambetka2/HerculeX
10. Matt Watts (mrwatts88). 2026. lattice-unroll: one surface per papyrus sheet, solved exactly from the public spiral-tracks data. GitHub repository (MIT). https://github.com/mrwatts88/lattice-unroll
11. Thomas Kelly (tf-kelly). 2026. scrolls: winding index for overlapping surface patches. GitHub repository (MIT). https://github.com/tf-kelly/scrolls
12. Joseph Balmaceda (abundantjoe). 2026. winding-sync: automatic relative winding constraints from CT, reconciled by L1 integer synchronization. GitHub repository (MIT). https://github.com/abundantjoe/winding-sync
13. Jean-Claude Picard, Maurice Queyranne. 1980. On the structure of all minimum cuts in a network and applications. Mathematical Programming Study 13, 8-16. https://doi.org/10.1007/bfb0120902
14. Pushmeet Kohli, Philip H. S. Torr. 2006. Measuring Uncertainty in Graph Cut Solutions - Efficiently Computing Min-marginal Energies using Dynamic Graph Cuts. ECCV 2006, 30-43. https://mlanthology.org/eccv/2006/kohli2006eccv-measuring
15. Kay Glatting, Jan Meyer, Sigurd Huber, Gerhard Krieger. 2025. Quantum Optimization for Phase Unwrapping in SAR Interferometry. IEEE JSTARS 18, 3488-3500. https://doi.org/10.1109/jstars.2024.3519701
16. Patrick M. Jensen, Niels Jeppesen, Anders B. Dahl, Vedrana A. Dahl. 2023. Review of Serial and Parallel Min-Cut/Max-Flow Algorithms for Computer Vision. IEEE TPAMI 45(2), 2310-2329; arXiv:2202.00418. https://arxiv.org/abs/2202.00418
17. Andrew V. Goldberg, Sagi Hed, Haim Kaplan, Pushmeet Kohli, Robert E. Tarjan, Renato F. Werneck. 2015. Faster and More Dynamic Maximum Flow by Incremental Breadth-First Search. ESA 2015, LNCS 9294, 619-630. https://doi.org/10.1007/978-3-662-48350-3_52
18. Michael Hubig, Steffen Suchandt, Nico Adam. 2004. A class of solution-invariant transformations of cost functions for minimum cost flow phase unwrapping. Journal of the Optical Society of America A 21(10), 1975-1987. https://doi.org/10.1364/josaa.21.001975
19. Mark de Berg, Andrés López Martínez, Frits Spieksma. 2023. Finding Diverse Minimum s-t Cuts. ISAAC 2023, LIPIcs 283, 24. https://drops.dagstuhl.de/storage/00lipics/lipics-vol283-isaac2023/LIPIcs.ISAAC.2023.24/LIPIcs.ISAAC.2023.24.pdf
20. Andrew V. Goldberg, Sagi Hed, Haim Kaplan, Robert E. Tarjan, Renato F. Werneck. 2011. Maximum Flows by Incremental Breadth-First Search. Algorithms – ESA 2011, LNCS 6942, 457–468. https://doi.org/10.1007/978-3-642-23719-5_39
