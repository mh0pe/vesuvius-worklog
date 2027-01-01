# Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators

*Preprint · Madison Steiner (`mh0pe`) · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/13-numerical-reproducibility-of-papyrus-ink-maps.tex) · [PDF](pdf/13-numerical-reproducibility-of-papyrus-ink-maps.pdf)*

## Abstract

Reader V5 selects an arithmetic format according to the graphics card used to detect ink in X-ray scans. We compared numerical errors, threshold decisions and agreement with high-resolution model maps. In nine adjacent tiles on each of two Herculaneum scrolls, computing the final weighted sum in 32 bits more than halved the mean discrepancy between implementations. Across 12 further neighbourhoods on three manuscripts, that sum produced the largest individual change in V5 at every site. Convolution order ranked first throughout for V3. On a T4 graphics processor, five arithmetic policies and a displaced tile grid were tested in 12 disjoint windows on three PHerc. 841 surfaces. Relative to 32-bit arithmetic, median window mean absolute errors were 0.000445 for bfloat16, 0.0000511 for float16 and 0.0000240 for float16 with a 32-bit final sum. At a threshold of 0.50, shifting the float16 grid by 96 pixels changed 5,072 of 440,605 decisions, compared with eight for float16 versus 32-bit arithmetic. In ten windows containing both reference classes, the median change in area under the receiver operating characteristic curve was zero for every intervention. With whole-number arithmetic, a T4 and a tensor processing unit reproduced the same V5 reverse map after 453 tiles and identical checksums for all 24 directional maps from an older detector at 12 sites. Agreement across devices leaves accuracy on independently labelled ink unresolved.

**Keywords** · mixed precision, fixed-point arithmetic, reproducibility, ink detection, numerical error

## 1. Introduction

Ink in carbonized Herculaneum papyri is found by neural networks that read X-ray computed tomography (CT) data along a traced sheet [1]. Several are public, among them Reader V5 [2], Reader V3 [3] and the organisers' small 9 µm models, here ink_9um [4].

**Related software.** The Rust implementation inkrs supports Reader V3 [5]. On 18 maps of PHerc. 343 with a separate hybrid model, its authors report speedups of 7.6 over inksweep’s fast mode [6] and 19 over the Vesuvius Challenge’s villa implementation on an RTX 5090. Their checks include correlation, pixel differences and coverage. For Reader V5, sheetstream reduces scan downloads [27], reader-v5-fast changes normalisation and blending [28], and a proposed NVIDIA implementation combines operations in CUDA kernels and uses float16 convolutions [29].

It is known that one network gives different outputs on different machines, mainly through vector instructions and the convolution method chosen at run time [7]. For language models the change is largest in bfloat16, smaller in float16 and almost absent in 32 bits [8]. Bfloat16 has the range of 32-bit numbers with fewer digits [9]. Networks for brain magnetic resonance imaging are numerically steady [10].

Climate modellers accept a port that cannot be told apart from accepted runs [11, 12], industry benchmarks any format if quality stays inside a preset margin [13]. Whole-number networks have been used since 2019 to get equal results on different hardware [14], lately for language models [15, 16, 17].

We measured how much individual operations change ink scores, compared those changes with the effect of moving the tile grid and tested whether they affect agreement with higher-resolution reference maps.

## 2. Data

The original comparison used public scans at 9.36 to 9.37 µm and 113 keV [18].

**Table 1. Input material for the original comparisons.**

| Scroll | Material | Use |
|---|---|---|
| PHerc. 841 | three published surfaces, 271 places with known ink (173 with holes cut in) | budget, limits, grid shift |
| PHerc. 814 | one published surface in two windows, 18 places | budget, limits |
| PHerc. 1545 | 36 traced sheets, 152.6 cm², no known ink | whole job, third scroll |
| PHerc. 1203 and 1545 | six places each | equality of whole-number maps |

A dagger (†) marks a figure that rests on a written report of ours: its raw file was not found or not opened.

"Known ink" is the organisers' ink map from a scan of the same surface at about 2.4 µm. It is a model's output, not a human reading.

**Readers.** In the original comparison, both main readers take 384 pixel tiles every 192 pixels, so each place is read four times and blended. Reader V5 mixes three answers just before its end: a 3D network on plain layers (0.44), the same network on refocused layers (0.36) and a 2D network (0.20). Reader V3 is smaller and always runs in float16 here. The ink_9um pair is older and weaker. No weights were retrained.

**Tuning.** Kernels were checked, and the number ranges of the whole-number V5 set, on tiles of PHerc. 841. PHerc. 814 is a fair test of rounding but not of finding ink, since V5 was taught on it.

## 3. Methods

**Error measures.** A map holds ink values from 0 to 1. We give the mean and largest absolute difference between two maps. The reference is the same network in 32 bits, itself at most 0.00000008 from 64 bits on the few tiles checked. Saved maps have 254 steps, so one step is 0.0039.

**One cause at a time.** On an A10 card, which uses bfloat16, we replaced single operations of the released network by those of our rewrite and kept the rest:
1. the final sum of V5's three answers in 32 bits instead of 16
2. products of a convolution added in another order
3. exact averages in the normalisation layers
4. the card's quick steps for exponentials and division
5. sums rounded once instead of two or three times

Each ran on a block of nine neighbouring tiles per scroll.

**Mixed-precision implementation.** We wrote kernels for the tensor cores of three NVIDIA cards (B300, B200, A100). They do the same sums in another order. Averages are whole-number sums, so a tile gives the same bytes wherever it stands in a batch. The last sum runs in 32 bits. Early builds ran V5 in bfloat16, later ones in float16. Lean proofs (366 statements) cover the layout and that every product is counted once, not rounding.

**Limits.** Six points were fixed for each reader, twelve in all:
1. match: median correlation with known ink over windows of 5.8 mm, 3 mm apart
2. false ink: share of blank papyrus above the level that finds 80% of the ink
3. faint ink: share of weak strokes found when 5% of blank papyrus is marked, and the match in the faintest third of the places
4. back: share of papyrus above the front's level when read from the back
5. size of the difference
6. overflow

The rule reached the server at 10:02 UTC on 24 December, the first result at 10:51, and its text never changed. Its reading did. Point 6 asks for no number too large for the whole-number sums, and also says that a tile holding one is drawn the old way. The first version met such a number and failed; later ones redraw the tile and count the point as met. Read strictly, V5 misses it by one tile.

Ranges of 95% for the change in match come from a paired bootstrap over blocks of 10 by 10 mm (2,000 draws).

**Whole-number implementation.** Activations are integers with 14 fraction bits. Each value and weight is split into two digits, so small that every partial sum of a convolution stays within 2^24, where 32-bit floats are exact. Everything after the sums is in integers too, since scaling can round as well [19]. Only the square root starts from a floating-point guess, which integer steps then correct. The arithmetic of ink_9um was proved in Lean 4, and the proved definitions were compiled and compared with the running code.

**Paired format and grid comparison.** On a T4 we used the released V5 weights and the three public PHerc. 841 surface stacks. For each surface a fixed seed selected four disjoint neighbourhoods with at least 60% support in a central 192 × 192 window. Overlapping 384 × 384 tiles supplied predictions in 32-bit arithmetic, bfloat16, float16, float16 with the final weighted sum in 32 bits, and calibrated whole numbers. The five arms used the same normalisation and overlap weights. A sixth arm displaced the float16 grid by 96 pixels in each direction and evaluated the same target pixels. We measured absolute probability differences, threshold crossings at 0.50 and agreement with a published high-resolution model map. For this last comparison we averaged 4 × 4 pixels, counted only fully supported sites and used the published positive cutoff of 128 and a 0.5 mm margin for negative sites. The window was the comparison unit. We did not select windows by a model score.

**Cross-device comparison of ink_9um.** Using the archived sampler with seed 1, we regenerated six scan arrays from each of PHerc. 1203 and 1545. Each array comprised 21 planes of 2,048 × 2,048 samples. We checked the full digest of every array across hosts and the fingerprint of each of two networks rebuilt from released weights and archived calibration. The T4 ran batches of 12 tiles with cuDNN disabled. The v5e-1 tensor processing unit (TPU) ran batches of 24 with automatic processor fallback disabled. Both runs used PyTorch 2.14.1. The TPU used TorchTPU 0.3.0 and libtpu 0.0.50. We computed a SHA-256 digest for each 512 × 512 output map in each direction and for the forward and reverse maps concatenated in that order. Each pair represents one site.

**Additional comparisons.** We examined a 28 December report on whole-number V5 inference on a TPU and two 30 December tests of floating-point inference. The first floating-point test used four 768 × 768 crops from PHerc. 172 and 343 at five depths per crop. It compared the same V3 and V5 inputs on two graphics processing units (GPUs). The second used two 384 × 384 crops from those scrolls, each in both depth orders, to compare Reader V4 implementations on an L4. V4 uses its own published weights. These tests have no independent ink labels. The six original acceptance criteria apply only to the original readers.

**Speed.** On one B200 we timed both readers on both faces of the same 36 sheets of PHerc. 1545, from program start to the last saved map. The earlier program (“Old”) ran both readers together using PyTorch and NVIDIA’s convolution library. It reproduced the released readers’ bytes on that card†. Its five-depth time is an extrapolation from one measured depth. We timed the new program separately with online and shared-disk inputs.

## 4. Results

### 4.1 Default arithmetic differs between cards

The released V5 uses bfloat16 on newer NVIDIA cards and float16 on older ones. All formats were compared on the same four tiles (two of papyrus, two made up) on one T4:

**Table 2. Mean numerical error and changes in quantised values on a T4.**

| V5 in | Mean distance from 32 bits | Saved pixels on another step |
|---|---|---|
| bfloat16 | 0.0006† | 15.5%† |
| float16 | 0.00007† | 1.6%† |
| whole numbers | 0.000036† | 0.9%† |

On nine tiles each of PHerc. 841 and 814, bfloat16 on an A10 changed 15.0 and 15.9% of the saved pixels.

On whole maps, a T4 and an A100 disagree in 9.1 to 10.0%† of the pixels of six maps of PHerc. 1203, nearly always by one step. On a surface of PHerc. 841 it is 10.3%†, with 0.17%† more than one step apart and at most 65 steps†; those places were not looked into. The format is the larger part, not all of it: with bfloat16 on the T4 too, 4.4%† were left on one place instead of 9.9 to 10.0%†. Reader V3, in float16 on both cards, differs in about 0.7%†.

**Interpreting changes in quantised pixels.** When a value moves by much less than one step, the chance that the saved step changes is 254 times the move. "One pixel in ten differs" means a mean move of 0.0004.

32 bits do not give equal bytes either: a third public reader, Hecate, run in 32 bits on an L4 and an A100, gave 57 different bytes of 8,192 on one place.

### 4.2 Contribution of the final sum to numerical error

This table compares the old program with an early build of the mixed-precision implementation in the same format, V5 in bfloat16 and V3 in float16. The format itself is therefore not among the causes; section 4.3 adds it. Values are means over whole tiles before blending. The nine tiles are neighbours: one place per scroll.

**Table 3. Mean absolute changes after individual operations and combinations.**

| Mean move, in units of 0.0001 | V5, 841 | V5, 814 | V3, 841 | V3, 814 |
|---|---|---|---|---|
| Last sum of three answers in 32 bits | 4.4 | 4.9 | n/a | n/a |
| Order of adding products | 3.0 | 2.4 | 0.6 | 0.6 |
| Exact averages | 1.7 | 1.2 | 0.5 | 0.5 |
| Quick exponentials and division | 1.7 | 1.2 | n/a | n/a |
| One rounding instead of two or three | 1.2 | 0.9 | 0.5 | 0.6 |
| The last four together | 3.0 | 2.5 | 0.6 | 0.7 |
| All five together | 5.6 | 5.7 | n/a | n/a |
| **Observed, old against new** | **5.5** | **5.4** | 0.5 | 0.7 |
| One input number changed in its last digit | 1.7 | 1.2 | 0.4 | 0.5 |
| *Left between old and new after:* the last sum | 2.3 | 1.7 | n/a | n/a |
| the other four | 5.8 | 5.7 | n/a | n/a |
| all five | 3.0 | 2.4 | n/a | n/a |

The causes do not add up: singly they sum to 11.9 on PHerc. 841, together they give 5.6. A change in the last digit of one input number does as much as each of three of the five. This is a noise floor that any disturbance sets off.

**Residual error after each intervention.** With the last sum in 32 bits, the distance between old and new falls from 5.5 to 2.3, on PHerc. 814 from 5.4 to 1.7. The other four don't reduce it, and after all five 3.0 and 2.4 are left. So one sum accounts for more than half of the difference. The rest is of the order of the noise floor and can't be assigned step by step. In the finished map, where four tiles are blended, the lead is smaller: 3.1 and 3.4 for the last sum, 2.7 and 2.3 for the order of adding. V3 has no such sum and sits at the floor.

**Variation across locations.** We repeated the original individual operation changes on a T4 at four disjoint locations on each of PHerc. 841, 814 and 500P2. Each location comprised nine adjacent 384 × 384 tiles at 192-pixel spacing, giving 108 tiles per reader. The baseline used the released network in bfloat16 for V5 and float16 for V3. We changed one operation at a time and measured the absolute difference in ink probability against that baseline. The reported ranges describe the 12 regions. The nine overlapping tiles within a region share scan data.

**Table 3a. Variation in the effect of each operation over 12 regions.** Entries are the median region mean absolute difference, with the smallest and largest region means in parentheses, in units of 0.0001 probability.

| Operation | V5 | V3 |
|---|---:|---:|
| Last sum in 32 bits | 4.39 (3.80–5.11) | Not applicable |
| Order of convolution accumulation | 1.77 (0.99–2.44) | 0.57 (0.23–0.89) |
| Exact normalisation averages | 1.68 (1.03–2.38) | 0.41 (0.16–0.73) |
| Fast exponential and division | 1.50 (0.96–2.02) | Not applicable |
| One rounding at the combined operations | 1.18 (0.82–1.62) | 0.39 (0.15–0.63) |
| All applicable operations together | 5.08 (4.71–5.45) | 0.58 (0.24–0.88) |

The final weighted sum was the largest individual intervention for V5 in all 12 regions. For V3, changing the order of convolution accumulation ranked first in all 12. Blending the tile predictions reduced the median V5 final-sum effect from 0.000439 to 0.000312. These results compare each intervention with the released arithmetic on the same T4. They quantify numerical sensitivity on three manuscripts without identifying which individual pixel predictions were correct.

### 4.3 Agreement with the 32-bit reference

**Table 4. Distance from 32-bit arithmetic by format and device.**

| V5 on tiles of PHerc. 841 | Card | Tiles | Mean distance | Largest |
|---|---|---|---|---|
| Released, bfloat16 | A10 | 9 | 0.00061 | 0.0038 |
| Same, only the last sum in 32 bits | A10 | 9 | 0.00038 | 0.0036 |
| Released, bfloat16 | B300 | 2 | 0.00064 | 0.0040 |
| New kernels, still bfloat16, ten runs | B300 | the same 2 | 0.00030 to 0.00041 | 0.0050 |
| New kernels, float16 | B300 | the same 2 | 0.000018 | 0.00025 |
| Released, float16 | T4 | 12 | 0.00007 | 0.0005† |

On PHerc. 814 the first two rows give 0.00062 and 0.00035. V3, in float16 all along, hardly changes: 0.00009 before, 0.00006 after.

The kernel rewrite alone did not improve numerical agreement. The distance stayed at 0.0003 to 0.0004 in all ten runs and fell to 0.00002 when the format changed. The gain does not need our kernels. In a separate run we computed the released network with PyTorch's own operations, rounded only the numbers going into and out of the convolutions, and kept averages and last sums in 32 bits. On six tiles of each scroll it lay 0.00024 and 0.00014 from 32-bit arithmetic in bfloat16, 0.000019 and 0.000012 in float16, and the released reader 0.00062 and 0.00061.

### 4.4 Effects on reference ink and threshold crossings

Where the tile grid starts is arbitrary. We moved it by 96 pixels on the three surfaces of PHerc. 841 (front, 271 places).

**Table 5. Grid and implementation effects on PHerc. 841.**

| Change | Mean move | Largest | Match, change (95% range) | False ink, % | Faint ink found, % |
|---|---|---|---|---|---|
| Grid moved by 96 px (T4, float16) | 0.0127 to 0.0135 | 0.22 | +0.0008† (-0.0055 to +0.0127)† | 11.88 to 11.37 | 43.33 to 44.48 |
| Old to new program (B300) | 0.00032 | 0.0057 | +0.0002 (-0.0005 to +0.0009) | 11.86 to 11.86 | 43.29 to 43.32 |

The grid moves the map about 40 times further than the rewrite does, and about 20 times further than bfloat16 moves it from exact arithmetic. For neither change does the 95% range of the match exclude zero. The first row was measured at full size, the second on maps averaged to a quarter of the size; on PHerc. 1545 the rewrite's full-size figure is 0.00033.

**Paired precision and grid effects on the same windows.** Four disjoint windows on each of the three PHerc. 841 surfaces contributed 440,605 supported native-resolution positions. A 32-bit final sum reduced the mean float16 probability error in all 12 windows. All three floating-point formats were evaluated on the same T4.

**Table 5a. Matched effects on PHerc. 841.** Each range gives the smallest and largest of 12 window means. Threshold changes are counts on the common support. The comparator is float32 on the original grid, except that the displaced-grid comparator is float16 on the original grid.

| Intervention | Median window mean absolute difference | Range of window means | Decisions crossing 0.50 |
|---|---:|---:|---:|
| bfloat16 | 0.000445 | 0.000402–0.000688 | 127 |
| float16 | 0.0000511 | 0.0000462–0.0000583 | 8 |
| float16 with 32-bit final sum | 0.0000240 | 0.0000201–0.0000379 | 8 |
| Whole-number reader | 0.0000313 | 0.0000211–0.0000613 | 19 |
| Float16 grid displaced by 96 pixels | 0.00905 | 0.00315–0.02551 | 5,072 |

Ten windows contained both reference classes on the quarter-resolution grid. The median paired change in reference AUC was zero for each intervention. Window-level changes ranged from −0.00199 to +0.00104 for bfloat16, the widest range among the four arithmetic comparisons. Moving the grid gave a wider range of −0.10768 to +0.04335. Two windows contained no reference-positive sites. The sampled windows represent three surfaces from one scroll, and their high-resolution targets are predictions from another model.

**A third scroll.** Over 20.6 million pixels of PHerc. 1545 the two V5 maps differ in 8.48%, all but 65 of them by one step. 24 pixels move by more than two steps, at worst 55 (0.22). A fixed cutoff at 0.40 of the scale moves 0.014% of the pixels across, one at 0.25 moves 0.66%. For V3, 0.98% differ, never by more than one step.

### 4.5 Numerical limits and processing times across devices

Worst value over fronts, backs and surfaces with holes, against the old program:

**Table 6. Observed extremes against the prespecified limits.**

| Point | Limit | V5, B300 | V5, A100 | V3, B300 |
|---|---|---|---|---|
| Match, median change | -0.002 | -0.0003 | -0.0003 | 0.0000 |
| Match, faintest third of places | -0.002 | -0.0003 | -0.0003 | -0.0001 |
| False ink, points | +0.1 | +0.01 | +0.01 | 0.00 |
| Faint ink, points | -0.2 | -0.02 | -0.02 | 0.00 |
| Back, points | +0.1 | +0.06 | +0.07 | 0.00 |
| Mean difference | 0.0005 | 0.00035 | 0.00035 | 0.00005 |
| Within 0.005 | 99.99% | 99.998% | 99.998% | 100% |
| Tiles with a number too large | 0 | 1 of 7,200, redrawn | 1 of 7,200, redrawn | 0 |

The lower ends of the 95% ranges for the change in match on inked faces lie between -0.0006 and -0.0001. A B200 gave the B300's bytes in 27 of 27 files. A B300 and an A100 still differ, by at most 0.0002† for V5.

**Table 7. Measured and extrapolated processing times by workload.**

| Measurement | Old | New | Times faster |
|---|---|---|---|
| Whole job, one depth, B200 | 364.9 s | 63.4 s | 5.8 |
| Drawing part of it | 347.8 s | 56.4 s | 6.2 |
| Five depths, five starts | 1,824.6 s (estimated) | 319.1 s | 5.7 |
| Five depths together, online store | 1,824.6 s (estimated) | 254.6 and 236.4 s | 7.2 and 7.7 |
| Five depths together, shared disk | 1,824.6 s (estimated) | 264.2 and 234.4 s | 6.9 and 7.8 |
| Two tiles by both readers, test surfaces, B300 | 29.2 ms | 3.69 ms | 7.9 |
| The same, readers alone, B200 | 35.0 ms, or about 29 | 3.75 to 3.78 ms | 9.3, or about 7.8 |
| The same, readers alone, A100 | 73.7 ms† | 16.1 ms† | 4.6 |

The five-depth baseline counts startup five times. Counting its 17-second startup once gave estimated speedups of 6.9 and 7.4 for the two online runs. The new program reproduced all 1,480 files byte for byte across configurations. The 35.0 ms measurement covered 200 tiles. At equal tile counts, the whole job implies about 29 ms per pair, giving the more conservative speedup of 7.8.

### 4.6 Cross-device agreement with whole-number arithmetic

**Table 8. Numerical and fingerprint agreement by reader and device.**

| Compared | Network | Equal |
|---|---|---|
| TPU v5e and two T4 cards, whole maps, both directions | ink_9um | 12 of 12 places† |
| T4 and TPU v5e-1, fresh output digests | ink_9um | 12/12 forward, 12/12 reverse, 12/12 paired |
| TPU and processor, output values | ink_9um | 1,572,864 of 1,572,864† |
| T4 and processor, output values, each of two networks | ink_9um | 1,572,864 of 1,572,864† |
| Two T4 cards, output values | Reader V5 | 1,179,648 of 1,179,648† |
| T4 and processor, output values | Reader V5 | 884,736 of 884,736† |
| TPU and A100, saved pixels, original float network (32 bits, default, bfloat16) | ink_9um | 95.0%, 80.2%, 73.9%† |

The first row refers to the historical report. The original T4 execution log is missing. The archived comparison program retained 20 hexadecimal digits of each raw input digest and 16 of each TPU map-pair digest. Every reconstructed input and map pair matched its respective prefix.

The second row uses fresh runs on both devices. All twelve raw input digests agreed in full, and both networks reproduced their archived numerical fingerprints. All 24 directional map digests matched across devices, as did the twelve digests of the paired maps. Each paired digest covers the same bytes as the two directional checks. The comparison therefore covers 12 sites on two manuscripts. It establishes reproducibility of the saved maps under the two tested configurations. Intermediate activations and the correctness of the ink calls were outside the comparison.

On PHerc. 1203, elapsed times per site were 51.43–158.85 s for the T4 and 3.02–91.64 s for the TPU. On PHerc. 1545 the respective ranges were 118.09–399.67 and 6.70–11.01 s. Timing began after each array was loaded and ended after map assembly and hashing. Batch sizes differed, and the first observation could include compilation. These timings cannot establish a hardware speed ratio.

**Whole-number V5 on a TPU.** In the 28 December run on a TPU v5e-8, the host processor and accelerator agreed on all 2,359,296 scores and depths from eight tiles, four of papyrus and four artificial†. For the 4,220 × 4,760 forward map of PHerc. 841, the recorded SHA-256 prefix matched the T4 result at both four and eight tiles per chip†. That run did not include a T4 comparison of the reverse map. All 12 map fingerprints agreed between the two TPU batch sizes†. That comparison varied batch size on the TPU alone. After compilation, processing both faces of a 2,048 × 2,048 map took 4.82 and 4.86 seconds, respectively†.

**Independent reverse-map comparison.** We repeated the reverse pass on a TPU v5e-1 and a T4. Each host independently reconstructed the same integer network from the released weights and the same verified PHerc. 841 scan stack. The two devices agreed on the raw integer logits in the first reverse tile. After all 453 tiles were stitched and averaged to one-quarter resolution, both 1,055 × 1,190 maps had the same full SHA-256 digest. This checks the saved intensities in the other direction on this surface. Agreement after stitching does not establish equality of every intermediate tile.

**Accuracy and cost.** On one whole surface of PHerc. 841 (453 tiles) the whole-number V5 scores 0.8845 against known ink and the original 0.8844 (area under the receiver operating characteristic curve, pixels as units). The saved maps differ in 1.5% of the pixels, each by one step. The full-size difference is 0.000065 on average and 0.0007 at most. It needs 2.38 s a tile on a T4, the original 0.30 s, so equality costs 7.8 times here.

**What is proved.** For ink_9um, every convolution sum is exact in any order of adding, no integer step overflows, and the square root is the exact whole-number root. The conditions were evaluated on the trained weights: 26 conditions over 27,712 channels, all met. The proved definitions gave the code's numbers in all 895,677 values of 21,526 cases. Nine planted mistakes were all noticed†; an earlier version of the comparison had missed five†.

**What is not proved.** The proofs cover the method, not the program or the chip. They assume that a convolution really multiplies and adds, and that four 32-bit steps before the root are right to one part in 28,674. NVIDIA's convolution library breaks the first: with it switched on, 65,540 of 1,179,648 values of V5 changed, also in its deterministic mode. The order of the blocks is not proved, and V5's extra steps have no proof.

### 4.7 Agreement within and between graphics cards

The optimised V3/V5 run reproduced all 100 native files on each card, including the saved ink values and offsets. Across cards, however, 86 individual reader decisions changed at a cutoff of 0.50. Requiring both readers to pass on the same face left 13 positives unique to the B200 and ten unique to the RTX PRO 6000 Blackwell Server Edition. The denominator of 1,065,800 supported positions includes repeated depths. These counts measure changes in selection. There were no labels with which to decide which choice was correct.

### 4.8 A range check does not ensure numerical agreement

On the L4, replay of V4 in strict 32-bit arithmetic reproduced all 589,824 reference logits and all 36,864 saved pixels. The first decoder convolution exceeded the range allowed by the fixed-point sum of squares on all four faces. Rescaling the weights and bias by one eighth and the normalisation constant by one sixty-fourth preserved the full-precision output and cleared the range warning.

**Table 9. V4 agreement after rescaling on the L4.**

| Arithmetic after rescaling | Saved pixels changed out of 36,864 | Supported positions crossing 0.50 at native resolution |
|---|---:|---:|
| 32-bit | 0 | 0 |
| float16 | 749 | 62 |
| bfloat16 | 4,977 | 584 |

The file test added a duplicate and a composite to the real crops. It replaced a whole face tile whenever a logit differed from the strict reference. With and without rescaling, both reduced formats required replacement of all eight computed face tiles. Final file equality therefore resulted from recomputation. For V4, a single 32-bit pass avoids performing both calculations.

### 4.9 Choosing a precision policy

For V5, the mixed-precision method reduced error relative to 32-bit arithmetic. It did not guarantee byte equality. Whole-number V5 was slower on the T4 and the accuracy comparisons used different tiles. The available evidence supports the following choices.

1. Specify the arithmetic format, device, software version and batch shape with each map.
2. Accumulate the last weighted sum in 32 bits. For V4, retain strict 32-bit arithmetic throughout.
3. Evaluate shifted-grid averaging on independent material before adopting it. The effect of a shift alone does not establish a gain from averaging.
4. Use a validated whole-number implementation when exact agreement across devices is required.

### 4.10 Matched effect of the final summation at two sites

Using the same 32-bit reference within each nine-tile region, a 32-bit final sum reduced the mean absolute tile error by 38.2% on PHerc. 841 and 43.4% on PHerc. 814. The reductions were 30.5% and 27.0% for the assembled map means and 4.5% and 5.9% for the largest tile errors. The choice of error statistic therefore affects the apparent benefit. Each manuscript contributed one tile neighbourhood. These contrasts cannot supply a range over independent sites or separate the grid displacement from arithmetic on all three PHerc. 841 surfaces.

The V5 author expressly excluded PHerc. 846B from weight training. The provenance records nonetheless identify its use for sheet-direction calibration and group it with PHerc. 846A, a named source. A limit on independently known ink would require a reference with documented provenance and disjoint evaluation regions.

## 5. Negative results and sources of error

- **The first rewrite was refused.** It differed by 0.0002 on average and 0.0051 at most, with no known cause. A later build with the same mean and 0.0050 at most was accepted the same day, once causes were named and the limits held.
- **An overflow test that fired too often.** The first float16 build redrew 51 of 7,200 tiles through a faulty division, after repair one.
- **An ordering fault.** On the A100 a thread could read a number before it arrived, and 4 of 105 passes changed bytes. Repeated runs found it, not the proofs.
- **Larger tiles** (report only†). They ran up to 2.2 times faster and scored about as well on intact sheets. On sheets with holes, match fell from 0.710 to between 0.687 and 0.697, and false ink rose from 11.7% to between 13.5 and 15.0%. Normalisation over the whole tile, a known source of tiling errors [20], may be the reason.
- **More tuning.** On a B200 at its 1,000 W limit, 18 further versions with equal bytes changed the time by -0.7 to +4.6%. Our 8-bit floats were 5.4 to 12.7 times slower.
- **Equal bytes in floating point.** Keeping every order of the old program gave 0 of 589,824† different numbers on an A10, but no speed.

## 6. Limitations

1. **Sampling.** The original operation comparison covered nine adjacent tiles at one site per scroll. The later twelve-region test provides a range over selected sites on three manuscripts. Neither sample estimates variation in all scans.
2. **Few tiles.** The early comparisons with 32-bit arithmetic used two to twelve tiles, with different tiles on different cards. The later matched comparison used twelve windows on one manuscript and one T4.
3. **Did it hold on a scroll it was not tuned on?** For rounding, yes: PHerc. 814 shows the same leading cause, and PHerc. 1545 keeps the limits on map difference. For ink it is open: PHerc. 814 has 18 places and V5 was taught on it, PHerc. 1545 has no known ink, and kernels were checked on PHerc. 841, which carries most of the score.
4. **Known ink is a model's map.** Our scores measure agreement with it, not with letters, and no papyrologist was involved.
5. **Reuse.** The same surfaces judged every build. We always compared with the original program, because small losses can add up [21].
6. **Hardware coverage.** All graphics cards were made by NVIDIA. The V4 comparison ran on the L4 only. Its result cannot be extended to the hardware used for V3 and V5 without a separate replay.
7. **Speed.** The whole-job timings cover one scroll on one B200, with a single baseline run. The packaged fast readers require a B200. The shared-disk workflow and the separate B300 build are outside that package. The packaged baseline replaces the timed V3 averaging step with PyTorch normalisation. We did not repeat the 36-sheet comparison with that replacement.

## 7. Discussion

The V5 comparisons address different sources of variation. Macêdo’s sheetstream fetches each needed scan chunk once and reports a reduction from 6.03 to 1.34 GB across three meshes, preserving the sampled layers byte for byte [27]. Malik’s reader-v5-fast reports small changes in ink maps with half-precision normalisation [28]. Muccio reports closer agreement with a 32-bit reference on one PHerc. 139 map using float16 convolutions [29]. We measured the contribution of the final weighted sum separately. We did not time these implementations, inkrs or inksweep on our 36 sheets.

Our causes agree in kind with a study of 75 platforms [7], and our ranking of formats with that for language models [8]. We add the size of each step in one network, and the grid shift as a scale. Public bit-accurate models of NVIDIA's matrix units [22] could check part of the budget. Elsewhere rounding matters more: in protein structure prediction the top answer changed in 18.0% of cases between two TPU generations [23].

Whole-number inference with equal results is published for language models and a 2D image model [15, 16]. Lean proofs tied to GPU code by tests appeared in September 2026, for a system that runs at about normal speed [17]. So our factor of 7.8 belongs to our digit scheme, not to exactness. Public 8-bit ink readers exist too, but keep normalisation in floating point [24]. We found no earlier bit-for-bit result covering a TPU, a graphics card and a processor. Proofs that reach running code exist for matrix products [25]; ours stop short.

One study advises the largest possible tile [26]; for this reader, sheets with holes speak against it.

## 8. Conclusions

Moving the tile grid changed more threshold decisions than any tested arithmetic policy on the three PHerc. 841 surfaces. Accumulating the final V5 sum in 32 bits reduced numerical error in each window. When exact agreement between devices was the goal, the whole-number implementations reproduced all 24 ink_9um maps and the V5 reverse map. These comparisons apply to the tested devices, grids and outputs. Determining whether they preserve faint ink requires independently labelled material.

## 9. Contributions and acknowledgements

Artificial intelligence agents under the direction of the project lead conducted the initial work between 23 and 28 December 2026. The paired device, arithmetic and sampling studies were repeated on 30 and 31 December 2026. One group wrote the kernels, budget, whole-number networks and proofs, a second ran the B200 tests. The project lead accepted or refused each version.

Domenico Russo provided Reader V5 (MIT code, CC BY-NC 4.0 weights) and the Reader V3 weights (MIT). The Vesuvius Challenge provided the villa inference code for V3 and the ink_9um models. Its scans, surfaces and sharp ink maps carry the CC BY-NC 4.0 licence. We also used Lean 4 and PyTorch.

## Data and code availability

**Public code, proofs, and benchmarks:**
- Blackwell B200/B300 CUDA Reader V5 + V3 renderer, Lean 4 exact-arithmetic/barrier proofs, benchmark CSVs, and PantheonSim simulated B200 CI: [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) (MIT).
- Exact 256-bin `uint8` histogram/`cv2.LUT` normalization PR for Reader V5: [DomRusso2/reader-v5#4](https://github.com/DomRusso2/reader-v5/pull/4).
- Portable CPU/OpenMP kernels, segment reader, and Stage-2 tile screening: [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) (MIT).
- Public changelog, benchmark data, and formal proof summary: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).

**Limitations on redistributed artifacts:** Reader V5 weights and raw output ink maps are **CC BY-NC 4.0** and must be downloaded from their upstream source rather than redistributed here. The historical combined timing baseline included an unreleased Reader V3 normalization helper; the public `fast_kit/both5.py` substitutes PyTorch's standard normalization (`35–37 ms` vs `35.0 ms` per tile pair on `PHerc. 841`). Raw archives of intermediate format/budget sweeps and the historical shared-disk prefetch daemon are retained offline.

**Data attribution & license:** Scroll-derived data and measurements follow the [Vesuvius Challenge Open Data](https://scrollprize.org/data) terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (`arXiv:2304.02084`).

## References

1. Giorgio Angelotti, Stephen Parsons, Federica Nicolardi, Youssef Nader, Sean Johnson, David Josey et al. (2026). Complete virtual unwrapping and reading of a rolled Herculaneum papyrus. arXiv:2606.29085 (preprint). https://arxiv.org/abs/2606.29085
2. Domenico Russo (2026). Reader V5: whole rows of letters on sheets it was never trained on (model and code). Software, GitHub and Hugging Face, weights CC BY-NC 4.0. https://github.com/DomRusso2/reader-v5
3. Domenico Russo (2026). Reader V3: clearer letters on scrolls it has never seen (model and code). Software, GitHub, MIT. https://github.com/DomRusso2/reader-v3
4. scrollprize (Vesuvius Challenge) (no date shown). 9 µm ink detection (model card, scrollprize/ink_9um). Model, Hugging Face. https://huggingface.co/scrollprize/ink_9um
5. praveenperera (GitHub handle) (2026). inkrs: fast native inference for the Vesuvius Challenge's models, written in Rust. Software, GitHub, created 13 November 2026. https://github.com/praveenperera/inkrs
6. inksweep (GitHub organisation) (2026). inksweep: GPU ink-detection depth sweeps for Herculaneum scrolls. Software, GitHub, MIT. https://github.com/inksweep/inksweep
7. Alex Schlögl, Nora Hofer, Rainer Böhme (2023). Causes and Effects of Unanticipated Numerical Deviations in Neural Network Inference Frameworks. NeurIPS 2023. https://papers.neurips.cc/paper_files/paper/2023/hash/af076c3bdbf935b81d808e37c5ede463-Abstract-Conference.html
8. Jiayi Yuan, Hao Li, Xinheng Ding, Wenya Xie, Yu-Jhe Li, Wentian Zhao et al. (2025). Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference. arXiv:2506.09501 (preprint). https://arxiv.org/abs/2506.09501
9. Dhiraj Kalamkar, Dheevatsa Mudigere, Naveen Mellempudi, Dipankar Das, Kunal Banerjee, Sasikanth Avancha et al. (2019). A Study of BFLOAT16 for Deep Learning Training. arXiv:1905.12322 (preprint). https://arxiv.org/abs/1905.12322
10. Inés Gonzalez Pepe, Vinuyan Sivakolunthu, Hae Lang Park, Yohan Chatelain, Tristan Glatard (2023). Numerical Uncertainty of Convolutional Neural Networks Inference for Structural Brain MRI Analysis. arXiv:2308.01939; Springer chapter, doi 10.1007/978-3-031-44336-7_7. https://arxiv.org/abs/2308.01939
11. James M. Rosinski, David L. Williamson (1997). The Accumulation of Rounding Errors and Port Validation for Global Atmospheric Models. SIAM Journal on Scientific Computing 18(2), 552-564. https://epubs.siam.org/doi/10.1137/S1064827594275534
12. A. H. Baker, D. M. Hammerling, M. N. Levy, H. Xu, J. M. Dennis, B. E. Eaton et al. (2015). A new ensemble-based consistency test for the Community Earth System Model (pyCECT v1.0). Geoscientific Model Development 8, 2829-2840. https://gmd.copernicus.org/articles/8/2829/2015/gmd-8-2829-2015.pdf
13. Vijay Janapa Reddi, Christine Cheng, David Kanter, Peter Mattson, Guenther Schmuelling, Carole-Jean Wu et al. (2020). MLPerf Inference Benchmark. ISCA 2020; arXiv:1911.02549. https://arxiv.org/abs/1911.02549
14. Johannes Ballé, Nick Johnston, David Minnen (2019). Integer Networks for Data Compression with Latent-Variable Models. ICLR 2019. https://research.google/pubs/integer-networks-for-data-compression-with-latent-variable-models/
15. Nathan Barry (2026). Eliminating Nondeterminism in LLM Inference via Integer-Only Arithmetic. NeurIPS 2026. https://neurips.cc/virtual/2026/loc/sydney/178970
16. Sayed Amir Karim (2026). Deterministic, Reproducible Inference in Exact Integer Arithmetic, and Verifiable Distributed Inference as Its Consequence. arXiv:2611.13730 (preprint). https://arxiv.org/abs/2611.13730
17. Perica Glavas, Maksym Yakovenko, Logan Allen (2026). Lockstep: Bit-Exact, Verifiable Transformer Inference at Parity Across Devices, for Dense and Mixture-of-Experts Models. Technical report, version 0.2.0, 10 September 2026. https://www.nockchain.org/lockstep.pdf
18. Vesuvius Challenge (2026). Vesuvius Challenge - CT Scans of Herculaneum Papyri. Data, Registry of Open Data on AWS, CC BY-NC 4.0. https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
19. Teng-Ruei Chen (2026). The Integer Alibi: Localizing Cross-Kernel Divergence in INT8-Quantized LLM Inference. arXiv:2608.13756 (preprint). https://arxiv.org/abs/2608.13756
20. Elena Buglakova, Anwai Archit, Edoardo D'Imprima, Julia Mahamid, Constantin Pape, Anna Kreshuk (2025). Tiling artifacts and trade-offs of feature normalization in the segmentation of large biological images. ICCV 2025; arXiv:2503.19545. https://arxiv.org/abs/2503.19545
21. Jean Feng, Scott Emerson, Noah Simon (2020). Approval policies for modifications to machine learning-based software as a medical device: A study of bio-creep. Biometrics 77(1), 31-44. https://pmc.ncbi.nlm.nih.gov/articles/PMC7946712/
22. Peichen Xie, Shuotao Xu, Yang Wang, Fan Yang, Mao Yang (2026). Bit-Accurate Modeling of GPU Matrix Multiply-Accumulate Units: Demystifying Numerical Discrepancy and Accuracy. arXiv:2511.10909v3 (preprint). https://arxiv.org/abs/2511.10909
23. Lorenzo Pazienza (2026). Same Seed, Different Top-Ranked Sample: Cross-Platform Reproducibility of AlphaFold 3 Inference on TPUs, GPUs, and CPUs. arXiv:2611.34462 (preprint). https://arxiv.org/abs/2611.34462
24. archie-fox (GitHub handle) (2026). vesuvius-lite: CPU/MPS ONNX runner for public MIT Vesuvius 2.5D ink models. Software, GitHub, MIT, created 18 December 2026. https://github.com/archie-fox/vesuvius-lite
25. Ariel E. Kellison, Andrew W. Appel, Mohit Tekriwal, David Bindel (2023). LAProof: A Library of Formal Proofs of Accuracy and Correctness for Linear Algebra Programs. ARITH 2023, 36-43. https://collaborate.princeton.edu/en/publications/laproof-a-library-of-formal-proofs-of-accuracy-and-correctness-fo/
26. G. Anthony Reina, Ravi Panchumarthy, Siddhesh Pravin Thakur, Alexei Bastidas, Spyridon Bakas (2020). Systematic Evaluation of Image Tiling Adverse Effects on Deep Learning Semantic Segmentation. Frontiers in Neuroscience. https://pmc.ncbi.nlm.nih.gov/articles/PMC7020775
27. Ricardo Macêdo (2026). sheetstream. Software, GitHub. https://github.com/ricardokraft11/sheetstream
28. Ammar S. Malik (2026). reader-v5-fast. Software, GitHub. https://github.com/Ammar-S-Malik/reader-v5-fast
29. Samuele Muccio (2026). Faster reading on NVIDIA cards. Reader V5 pull request 3, GitHub, 28 December. https://github.com/DomRusso2/reader-v5/pull/3
