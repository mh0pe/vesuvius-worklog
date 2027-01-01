# Silent loss of precision in transposed convolutions on a tensor processing unit during papyrus surface segmentation

*Research preprint · 31 December 2026 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/20-tpu-transposed-convolution-precision-loss.tex) · [PDF](pdf/20-tpu-transposed-convolution-precision-loss.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the single-layer transposed-convolution precision experiments (with no scroll data), the root-cause analysis in `torch_xla/csrc/convolution.cpp` (reported upstream in [`pytorch/xla#9779`](https://github.com/pytorch/xla/pull/9779)), the 64-bit reference and StableHLO gradient-lowering verification, the independent 64-operation DRUNet denoiser evaluation, and the `PHerc. 172` voxel-classification test. One whole-network subsection evaluated on embargoed crops has been omitted from this public preprint pending organizer publication clearance through 25 June 2027.

## Abstract

Does a request for highest precision reach every layer of a surface segmentation network on a tensor processing unit (TPU)? We inspected the compiler input for a TPU v5e running PyTorch/XLA 2.9.0 and compared its outputs with those of a 32-bit host processor implementation. In a single-layer test with no scroll data, a transposed convolution ignored the highest-precision setting and produced a maximum absolute difference of 0.01735 against the processor, compared with 0.0000014 after rewriting the layer as an ordinary convolution plus output rearrangement. On one prespecified PHerc. 172 crop, 172 of 178 convolutions carried the precision setting; the six transposed convolutions omitted it. The six-layer rewrite restored the setting on all 178 convolutions and reduced disagreements with the processor from 441 to 11. Of the 442 decisions changed by the rewrite, 212 gained agreement with a published recto band and 230 lost it. Dice rose from 0.086202 to 0.086212. The proofread automated band can omit other surfaces. Three transposed layers in a second trained network (DRUNet, 64 convolutions) also lacked the precision setting. In a separate single-layer backward-pass test, both gradient convolutions omitted it. Rewriting the adjoints reduced maximum weight-gradient error against a 64-bit reference from 0.0196 to 0.00000250. The repair improved numerical agreement, with little change in band overlap on the tested crop. Effects on sheet continuity and training remain unknown.

**Keywords** · numerical precision, transposed convolution, hardware acceleration, reproducibility, surface segmentation

## 1. Introduction

Tensor processing units (TPUs) are chips for neural networks. By default they multiply at reduced precision. A user who needs 32-bit accuracy sets one option.

Moving a scientific program to new hardware needs a rule for accepting the result. Climate science started from the growth of rounding errors [1] and now uses statistical tests against accepted runs [2, 3, 4]. A plasma code reached equal bits on processors and graphics cards, with the warning that equal bits don't make a result right [5]. Another method saves the state around each step and compares the port with it [6].

One neural network and one input gave different outputs across 75 platforms [7]. For AlphaFold 3, accelerators agreed on 98.0 to 99.7% of top predictions in 32 bits at the highest matrix precision [8]. That assumes the option is obeyed. A study of deep learning software found 77 faults that give wrong results with no message [9].

We report one such fault. In our search of 27 December 2026 we found no public report of it.

## 2. Data

**Network.** The public surface network of the Vesuvius Challenge, used unchanged. For each voxel it gives the probability that the voxel lies on the written side of a sheet. The model card names PHerc. 139, 1667, 343P, 500P2 and MANBp as its training papyri. PHerc. 172 does not appear on that list. No case-level training manifest was available. We held the weights fixed.

**PHerc. 172 crop.** For a classification test we selected the first PHerc. 172 entry in the sorted public [Vesuvius Challenge recto dataset](https://dl.ash2txt.org/datasets/seg-derived-recto-surfaces/readme.md) [20] before examining its predictions or label values. The image and label each measured 170³ voxels. We retained the central 128³ voxels of each. The Scroll 5 labels derive from automatically generated segments that were visually proofread, voxelised and thickened. The generating algorithm is unspecified. Additional surfaces can lie outside these bands.

**Machines.** One TPU v5e chip. PyTorch/XLA 2.9.0 ran with PyTorch 2.9.0 and TPU library 0.0.21. Later compiler exports used TorchTPU 0.3.0 [11] with PyTorch 2.14.1 and library 0.0.50. The primary surface-network comparison used the same network in 32 bits on a host processor with 12 threads.

**Single layers.** Random inputs and weights from a fixed seed.

## 3. Methods

**Validation protocol.** The project ports scientific code to TPUs by first freezing the original's outputs. In a separate port to JAX, 1,805 frozen cases of 117 functions were compared on bytes, types, shapes, final state and raised errors. An early version passed 1,668; four later runs passed all. The same cases had guided the repairs, so this is no independent test. TPU 64-bit numbers are pairs of 32-bit numbers and lose digits [12], so the port carries them as whole-number words. A catalogue of 4 December 2026 shows the need: of 84 comparisons of scroll code on TPU with another machine, 17 failed their pass mark. It is a collection, not a sample, and sealed material is left out.

**Initial discrepancy.** The surface network had no frozen processor output. Its TPU output was checked against its own earlier output, which it repeated to the byte. Comparison against a newer runtime (TorchTPU) and a 32-bit host processor run revealed voxel-classification discrepancies that sided with the newer runtime.

**Reading the program.** The runtime turns the network into a program for the TPU compiler. There, a convolution carries a precision mark if one was set. We counted the marks. The counting run gave the same bytes as the plain run.

**Single-layer test.** One transposed and one ordinary convolution, in four settings (Table 1). In the third, we turned off, in memory, a hidden switch that the source reads: a diagnosis, not a repair.

**Repairs.** Each transposed convolution became an ordinary one plus a rearrangement of its output, with the same weights.

**Measures.** A **flip** is a voxel whose probability falls on the other side of .5 than on the processor. Units are the voxel and the crop. We give no confidence intervals: outputs repeat exactly, and a single crop is not a sample of anything wider.

**Recto-band comparison.** On PHerc. 172 we ran the native processor reference, the original PyTorch/XLA network and the six-layer rewrite in separate processes. We verified the checkpoint, 35 source files, normalised input and software versions, requested highest precision on each TPU run and inspected the resulting compiler inputs. We classified probabilities of at least 0.5 as positive. For every voxel we compared each prediction with the published band. Dice equals twice the true-positive count divided by the sum of the predicted and labelled positive counts. We also counted the changed decisions that gained or lost agreement with the labels. Spatial dependence and a single crop preclude inference about other regions.

## 4. Results

### 4.1 One layer, no scroll data

**Table 1. One layer on the TPU against the processor.** Largest absolute difference over 1,769,472 output values (transposed) and 221,184 (ordinary); the outputs have a root mean square near 1.

| Setting | Transposed: mark | Transposed: difference | Ordinary: mark | Ordinary: difference |
|---|---|---|---|---|
| Highest precision set | none | .01735 | highest | .0000020 |
| Nothing set | none | .01735 | none | .01044 |
| Highest set, hidden switch off | highest | .0000014 | highest | .0000020 |
| Highest set, layer rewritten | highest | .0000014 | highest | .0000020 |

The historical TPU results were recounted from stored result files or commit records. The later gradient experiment is identified separately.

The first two rows give the same bytes for the transposed layer, so the setting never reaches it. The last two also agree to the byte. A second kernel size behaved the same (.01748 and .0000019). All values repeated exactly in three sessions.

### 4.2 The cause in the public source

The runtime's own text for the option says that it covers matrix products and convolutions. Ordinary convolutions are given the user's precision. Transposed ones go through a helper that isn't given it [13]. The helper reads an unrelated switch, which starts in the position for low precision and which the runtime offers no way to change. Its file is the same, byte for byte, in versions 2.8.0 and 2.9.0 and in the main line as read on 8 December 2026.

A change of 23 May 2023 removed the precision argument from the two helpers involved [14]. We read this in the code and tested no older version. The ordinary-convolution backward pass uses the same helpers. The later gradient experiment below tests whether the precision mark survives this path.

A one-line change to the source should make the helpers follow the setting. We didn't build or test it during these experiments (see the Scope Note and Section 10 for the subsequent upstream pull request).

### 4.3 Repeatability and agreement with an independent reference

For a comparison where the expected answer was exact, we examined the 28 December run of Reader V5. This is a different computation. It draws ink maps in whole numbers, splitting products into small terms so the convolution sums can be represented exactly. We distinguished tests that reuse the same arithmetic on the same device from those that compare outputs across devices.

**Table 2. Validation of the whole-number ink reader on a TPU v5e-8.**

| Comparison | Result | What it tests |
|---|---|---|
| One tile on each of eight chips | All agreed | Variation among chips |
| Four versus eight tiles per chip | All 12 map fingerprints agreed | Sensitivity to batch size |
| Eight tiles against the host processor | All 2,359,296 scores and depths agreed | Output values on four papyrus and four artificial tiles |
| Forward map of PHerc. 841 against the earlier T4 run | The recorded 16 hexadecimal digits of the digest agreed at both batch sizes | Agreement of a saved map across devices |

The first two checks would also pass for a systematic error repeated on every chip. The processor supplied an expected value for every output on the eight tiles. The T4 comparison tested a much larger object but only in the forward direction. It did not compare intermediate layers. The whole-number reader bypasses the floating-point question in Table 1, which still requires its own single-layer test and inspection of the compiler input.

### 4.4 Gradient lowering and compiler inputs from a later runtime

We ran the backward pass of a stride-one ordinary 3D convolution in PyTorch/XLA 2.9.0 using a fixed random input, weights and output cotangent. Each setting ran in a fresh process. On the XLA processor backend, requesting highest precision marked the forward convolution. Both convolutions in the joint gradient graph retained default precision. Rewriting each adjoint as an ordinary forward convolution restored the highest mark. All three settings produced the same CPU-backend bytes for both gradients. Against native 64-bit arithmetic the largest differences were 7.88 × 10⁻⁸ for the input gradient and 3.65 × 10⁻⁶ for the weight gradient. The processor experiment separates precision annotation from device-dependent numerical effects.

On one TPU v5e with the same PyTorch/XLA 2.9.0, PyTorch 2.9.0 and libtpu 0.0.21 as the original single-layer experiment, the default and highest settings produced identical bytes for both native gradients. Highest reduced the forward maximum absolute error against the 64-bit reference from 0.00985 to 0.000000687. The input-gradient maximum remained 0.000409 across 27,648 outputs and the weight-gradient maximum remained 0.0196 across 3,456. Expressing the adjoints with marked ordinary convolutions reduced those maxima to 0.0000000215 and 0.00000250, respectively. Disabling the historical precision switch for a separate diagnostic restored both highest marks and reproduced the rewritten gradients to the byte. The same fixed input, weights and cotangent were used in every arm. This is a single backward pass, so its differences do not quantify the effect on learning across updates.

The effect also extended beyond the largest error. We divided the mean absolute error for each operation by its counterpart after the precision change, using the same 64-bit reference and the same inputs. For the forward calculation, the error with default precision was about 29,100 times the error with the highest setting. For both native gradients the ratio was exactly one. Rewriting the two adjoints reduced their mean absolute errors by factors of about 37,800 for inputs and 18,900 for weights. These ratios describe numerical error on a single stored probe. They give no estimate of the number of sheet classifications that would change.

We also inspected the full source-bound compiler inputs exported by TorchTPU 0.3.0 for Reader V3, TRACE v3b and Rectina m4. Each archived program contained 71 convolutions, including five with dilated inputs. Every convolution specified highest precision on both operands. These related readers share a graph structure, and two exports have matching graph bytes. The count establishes what the later compiler received. These exports do not give a same-input numerical comparison with the older runtime.

### 4.5 Independent network and manuscript

We evaluated the frozen public DRUNet grey-image denoiser on a 64 × 64 central slice crop from a native PHerc. 139 overview block. The 8-bit intensities were divided by 255 and the supplied noise channel was fixed at 15/255. The model contained three stride-two transposed convolutions. On a TPU v5e running PyTorch/XLA 2.9.0 with highest precision requested, its compiler input contained 64 convolutions. The three transposed operations were the only ones without highest marks. Against the same network in native 32-bit processor arithmetic, the 4,096 output intensities had a maximum absolute difference of 0.000416 and a mean absolute difference of 0.0000522. Replacing each transposed convolution by a 1 × 1 forward convolution and a pixel rearrangement preserved the trained coefficients. All 64 operations were then marked highest. The maximum difference fell to 0.000000536 and the mean to 0.0000000564. In the default-precision control all 64 operations were unmarked and the maximum difference was 0.00241. We then exported the same frozen denoiser on the same input under TorchTPU 0.3.0 with PyTorch 2.14.1 and libtpu 0.0.50. All 64 operations in its StableHLO program carried highest marks on both operands, including the three input-dilated convolutions. The model and input digests matched those in the older-runtime test. These are reconstruction intensity differences in one crop. No ground truth for denoising quality or sheet segmentation was used.

### 4.6 Sheet classification on PHerc. 172

In the original TPU graph, 172 of 178 convolutions carried the requested precision. All 178 did after the rewrite. On this crop, 436 decisions moved into agreement with the host processor and six moved out of agreement. Disagreements fell from 441 to 11. There were 159,881 labelled voxels in the 2,097,152-voxel crop.

**Table 3. Classifications relative to the published PHerc. 172 recto band at 0.5.** The last column compares each prediction with the native processor at the same voxel.

| Implementation | True positive | False positive | False negative | Dice | Flips from processor |
|---|---|---|---|---|---|
| Native processor | 23,269 | 356,617 | 136,612 | 0.086219 | 0 |
| Original TPU | 23,263 | 356,590 | 136,618 | 0.086202 | 441 |
| Rewritten TPU | 23,267 | 356,612 | 136,614 | 0.086212 | 11 |

Comparing the two TPU predictions directly, 442 decisions changed. Of these, 212 gained agreement with the published band and 230 lost it. The change computed before rounding the individual Dice scores was +0.0000107. Both implementations had low overlap with this reference. The repair gained four true positives and added 22 false positives on balance. Thus Dice rose slightly even as the total number of correctly classified voxels fell by 18. Dice omits true negatives and gives the additional true positives greater influence here.

**Sensitivity to the numerical reference.** The earlier five-thread processor run on another host recorded 356,618 false positives and reproduced its own probability array on repetition. Restricting the Colab processor to five threads recovered those counts, although the probability digests differed between hosts. On the Colab host, changing from twelve to five threads changed one classification and shifted probabilities by at most 8.65 × 10⁻⁷. Disagreements with the five-thread processor numbered 442 before and 10 after repair. Both TPU predictions stayed fixed throughout this exploratory check.

## 5. Negative results and sources of error

- **Our own checks.** For three weeks the stored checks on this network compared its TPU output only with its own earlier output. The match was perfect and the fault was in both.
- **A second fault, not ours to claim.** We also repaired a store of compiled programs that was written but never read; that fault and its repair were public before our work [15, 16].

## 6. Limitations

- **Two networks and one affected chip type and version.** The surface network and a denoiser both showed the precision omission. Only the surface network was evaluated for voxel classification differences. The separate whole-number ink reader provides a comparison of validation methods. The single-layer test suggests that any network with transposed convolutions is affected on this version; we haven't shown it.
- **Sheet accuracy.** The PHerc. 172 evaluation contributed one development crop with a partial, thickened reference. A false positive against that band can lie on an unlabelled surface. We did not measure connectivity, tracing errors or downstream reading accuracy.
- **The runtime is deprecated,** by the notice on its repository page as read on 27 December 2026. The finding bears only on work done with it.
- **Runtime versions.** The exported programs examined for TorchTPU 0.3.0 belong to different networks. Their precision marks cannot establish how PyTorch/XLA 2.9.0 executed the surface network beyond the direct PHerc. 172 and DRUNet compiler inspections.
- **Numerical reference.** The processor comparison measures implementation agreement. The single-layer probes also use a 64-bit reference. Only the PHerc. 172 experiment compares surface predictions with external labels.

## 7. Discussion

Earlier work traces differences between platforms to processor instructions and to the convolution method chosen at run time [7]. Here a setting is accepted, reads back as set, and is ignored by one kind of layer: a silent fault in the sense of [9]. For studies that set the highest precision to make machines agree [8], the compiler input offers a direct test of whether each layer received the setting. Another silent TPU fault, reported on 30 November 2026, loses small terms in 64-bit products even at the highest setting [17]; ours concerns 32-bit numbers.

The PHerc. 172 test separated two questions. The rewrite brought voxel decisions much closer to the processor implementation. Yet it changed agreement with the published band in both directions, leaving Dice within 0.000011 of its original value. A numerical reference can reveal a precision fault even where its correction has little effect on a particular overlap score. Testing a geometric consequence requires following the same sheet through the changed voxels.

A recent benchmark also scores ports to JAX against frozen outputs [18]. Our case adds that these must come from an independent original.

## 8. Conclusions

The runtime omitted the requested precision on six transposed convolutions in the surface network, on three transposed convolutions in DRUNet, and on both gradient convolutions in a single-layer backward pass. On a PHerc. 172 crop, rewriting the six transposed layers reduced discrepancies with the processor from 441 to 11 while Dice against a published band rose by 0.000011. The distinction matters for validation. Comparing a program against its own earlier output missed the fault, and matching an independent implementation more closely did little to improve this particular overlap score. Effects on connected sheet traces and on training trajectories remain open.

## 9. Contributions and acknowledgements

Experiments, code and text are by artificial intelligence agents under the direction of the project lead; the runs, of October to December 2026, are by its earlier agents. The surface network is by the Vesuvius Challenge (MIT, by its card), and so is the code that loads it (MIT). The scans are from the Vesuvius Challenge open data (CC BY-NC 4.0) [10], citing EduceLab-Scrolls (Parsons et al. 2023, `arXiv:2304.02084`) [19]. The Vesuvius Challenge recto dataset [20] supplies the PHerc. 172 image and proofread reference band. The trained DRUNet denoiser and its DPIR implementation are by Kai Zhang and colleagues. PyTorch/XLA and TorchTPU are by their contributors.

## 10. Data and code availability

**Public code, upstream report, and datasets:**
- Upstream PyTorch/XLA pull request addressing the omitted precision argument in `torch_xla/csrc/convolution.cpp` [13]: [`pytorch/xla#9779`](https://github.com/pytorch/xla/pull/9779).
- Whole-number ink-map renderer and reproducibility checks: [mh0pe/fast-ink-maps](https://github.com/mh0pe/fast-ink-maps).
- Accelerator utilities and port verification tooling: [mh0pe/vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators).
- Public changelog and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Public surface network (`scrollprize/surface_recto_3dunet`, revision `8ce8a462`) and PyTorch/XLA runtime source [13].
- Public `PHerc. 172` recto dataset [20] and underlying open CT scans from [Vesuvius Challenge - CT Scans of Herculaneum Papyri](https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/) [10] (**CC BY-NC 4.0**).

**Note on exclusions and scope:** Nothing in the single-layer precision tests or gradient-lowering probes involves scroll data. One whole-network subsection evaluated on embargoed crops has been omitted from this public preprint pending organizer publication clearance through 25 June 2027. No private repository records or crop positions are included.

**Data attribution & license:** Scroll-derived data and measurements follow the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [19].

## References

1. James M. Rosinski, David L. Williamson (1997). The Accumulation of Rounding Errors and Port Validation for Global Atmospheric Models. SIAM Journal on Scientific Computing 18(2), 552-564. https://epubs.siam.org/doi/10.1137/S1064827594275534
2. A. H. Baker, D. M. Hammerling, M. N. Levy, H. Xu, J. M. Dennis, B. E. Eaton et al. (2015). A new ensemble-based consistency test for the Community Earth System Model (pyCECT v1.0). Geoscientific Model Development 8, 2829-2840. https://gmd.copernicus.org/articles/8/2829/2015/gmd-8-2829-2015.pdf
3. Daniel J. Milroy, Allison H. Baker, Dorit M. Hammerling, Elizabeth R. Jessup (2018). Nine time steps: ultra-fast statistical consistency testing of the Community Earth System Model (pyCECT v3.0). Geoscientific Model Development 11, 697-711. https://gmd.copernicus.org/articles/11/697/2018/
4. Christian Zeman, Christoph Schär (2022). An ensemble-based statistical methodology to detect differences in weather and climate model executables. Geoscientific Model Development 15, 3183. https://gmd.copernicus.org/articles/15/3183/2022/
5. Matthias Wiesenberger, Lukas Einkemmer, Markus Held, Albert Gutierrez-Milla, Xavier Sáez, Roman Iakymchuk (2019). Reproducibility, accuracy and performance of the Feltor code and library on parallel computer architectures. Computer Physics Communications 238, 145-156. https://doi.org/10.1016/j.cpc.2018.12.006
6. A. C. Minor, W. Feng (2022). Applying the Midas Touch of Reproducibility to High-Performance Computing. IEEE HPEC 2022. https://synergy.cs.vt.edu/pubs/papers/minor-applying-computing-hpec2022.pdf
7. Alex Schlögl, Nora Hofer, Rainer Böhme (2023). Causes and Effects of Unanticipated Numerical Deviations in Neural Network Inference Frameworks. NeurIPS 2023. https://papers.neurips.cc/paper_files/paper/2023/hash/af076c3bdbf935b81d808e37c5ede463-Abstract-Conference.html
8. Lorenzo Pazienza (2026). Same Seed, Different Top-Ranked Sample: Cross-Platform Reproducibility of AlphaFold 3 Inference on TPUs, GPUs, and CPUs. arXiv:2611.34462 (preprint). https://arxiv.org/abs/2611.34462
9. Florian Tambon, Amin Nikanjam, Le An, Foutse Khomh, Giuliano Antoniol (2021). Silent Bugs in Deep Learning Frameworks: An Empirical Study of Keras and TensorFlow. arXiv:2112.13314 (preprint). https://arxiv.org/abs/2112.13314
10. Vesuvius Challenge (2026). Vesuvius Challenge - CT Scans of Herculaneum Papyri. Registry of Open Data on AWS, CC BY-NC 4.0 (data). https://registry.opendata.aws/vesuvius-challenge-herculaneum-scrolls/
11. Claudio Basile, Michael Voznesensky, Gunhyun Park, Ben Wilson, Parker Holloway, Zhanyong Wan et al. (2026). TorchTPU - A Hybrid Eager/Compiled Architecture for Native PyTorch Execution on TPU. arXiv:2610.24161 (preprint). https://arxiv.org/abs/2610.24161
12. The JAX authors (no date). Numerical accuracy (section "float64 on TPU"). JAX documentation. https://docs.jax.dev/en/latest/accuracy.html
13. PyTorch/XLA contributors (2026). torch_xla/csrc/convolution.cpp (master branch). GitHub pytorch/xla, as read 27 December 2026 (software). https://github.com/pytorch/xla/blob/master/torch_xla/csrc/convolution.cpp
14. cowanmeg (GitHub user) (2023). Tf pin update (#5023). GitHub commit pytorch/xla 3150573, 23 May 2023 (software). https://github.com/pytorch/xla/commit/3150573fcafa06b6f5e4321964f9b437f224d37a
15. Chenyaaang (GitHub user) (2025). tpu torch xla is not using xla_cache. GitHub issue pytorch/xla #9094, 5 May 2025. https://github.com/pytorch/xla/issues/9094
16. shr1ram (GitHub user) (2026). Fix persistent compilation cache not working on TPU. GitHub pull request pytorch/xla #9759, 23 March 2026. https://github.com/pytorch/xla/pull/9759
17. INTOSYN (GitHub user) (2026). [XLA:TPU] float64 dot_general drops small terms: an all-positive dot product is off by 3.8e-6. GitHub issue openxla/xla #54232, 30 November 2026. https://github.com/openxla/xla/issues/54232
18. Tao Feng, Jiefeng Chen, Linxin Song, Yufan Zhuang, Yue Huang, Bhavana Dalvi Mishra et al. (2026). T2J-Bench: Benchmarking Coding Agents on Execution-Grounded PyTorch-to-JAX Repository Migration. arXiv:2605.29054 (preprint). https://arxiv.org/abs/2605.29054
19. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales (2023). EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
20. Vesuvius Challenge (2026). Derived recto surface dataset (PHerc. 172). Vesuvius Challenge data server, CC BY-NC 4.0 (data). https://dl.ash2txt.org/datasets/seg-derived-recto-surfaces/readme.md
