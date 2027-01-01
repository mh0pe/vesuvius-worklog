# Executable research protocols and fault detection in scientific software written by artificial intelligence agents

*Research preprint · 1 January 2027 · Not peer reviewed · Prepared with AI agents under author direction*

*Formats: **Markdown** · [LaTeX](latex/07-executable-research-protocols-and-fault-detection.tex) · [PDF](pdf/07-executable-research-protocols-and-fault-detection.pdf)*

> **Public Preprint Scope Note:** This public preprint reports the audit of `415` registered decision rules, the blinded 40-rule recoding across two dated code versions (`07.01`, **Complete**), the 13-deliverable planted-fault and matched-change comparisons, the blinded 300-statement reproducibility audit (`07.04`, **Complete**), the held-back-data governance review, and the `PHerc. 172` padding-byte check. One paragraph in `Section 4.6` of the internal draft reporting a geometric face-adjacency count on public labelled cubes of an embargoed specimen (and its accompanying limitation bullet) has been omitted pending organizer publication clearance through 25 June 2027. Two follow-up checks remain **Partial**: the external workshop comparison (`07.02`) identified nine candidate leads rather than ten dated registration-and-implementation pairs, and the matched source-change evaluation (`07.03`) covered 12 of 13 deliverables (excluding execution of the held-back-data guard) with purposively selected changes.

## Abstract

How often can scientific software written by artificial intelligence agents execute a registered decision rule, and which faults do its tests detect? In one project on X-ray scans of papyri, an audit found that 171 of 415 registered rules (41%) could be computed in a real run. A blinded reader from a different model family agreed with the audit on 38 of 40 sampled rules. Three audit ratings were inferred by elimination. Two readers each found five gains by December but agreed on only four of the five rules. In eight deliverables, tests detected 777 of 789 faults on the authors’ final lists and 77 of 147 on lists from later reviewers who targeted gaps. When existing and reviewer-contributed tests faced the same 36 changes across seven deliverables, they detected 17 and 22 respectively. Only three changes were detected by both. In five further deliverables, existing tests detected 13 of 18 changes and checks adapted from independent review calculations detected 14. Reviewers also classified 145 of 5,281 selected statements as wrong. In a fresh assessment of 300 sampled rows, both readers left 118 unresolved, including all seven previously classified as wrong. In a separate case, an independent check counted two padding bytes as image data and rejected a valid file. The matched comparisons identify complementary coverage, but purposive fault selection and the absence of a human comparison limit what can be attributed to reviewer independence.

**Keywords** · research software, preregistration, mutation testing, artificial intelligence, reproducibility

## 1. Introduction

A plan registered before the numbers are seen is meant to stop an analyst from choosing the rule afterwards. Among people its weak points are known. In 300 psychology studies the plans often lacked the detail needed to carry them out [1]. Two of 27 early registered studies followed the plan without deviation [2].

An artificial intelligence (AI) system can write the plan, the code, the tests and the report for the same study. Registered protocols for experiments with language models could not always run as written [3]. With a generic agent loop, 22 to 45% of runs keep the structure of the plan that the agent declared [4]. A registration workflow for agents made numbers traceable but did not measurably reduce wrong headline claims [5].

Tests are usually judged with planted faults, also called mutants [6]. The score is a useful signal only when the tested code is assumed to be correct [7]. Tests written by language models can have high coverage and check little [8].

A literature check of 27 December 2026 found no count of registered rules that a program cannot execute, and no paired comparison, in working scientific code, of faults chosen by the author's side and by another agent.

## 2. Data

We study code and text; no scan is measured here. The programs process public X-ray scans of Herculaneum papyri, their labels, or synthetic data. A *work package* is a group of experiments with its own plans. A *deliverable* is one analysis handed over with its programs and tests.

**Table 1. Material**

| Material, date in 2026 | Unit | Count |
|---|---|---|
| Audit of registered plans, 29 August | threshold, kill rule, halt, control or pinned input | 415 |
| Frame for the second coder, 27 December | decision rule | 196, 40 drawn |
| Fault lists of 13 deliverables, 22 December | planted code fault | 951 and 236 |
| Matched follow-up, 30 December | one source change evaluated by both sets of checks | 36 across seven deliverables with pre-existing tests, 18 across five with adapted review checks |
| Bookkeeping code, 22 December | line changed by program | 3,384 |
| Review tables, 22 December | written statement | 5,281 |
| Lineage table, 22 December | group of scrolls or fragments | 35 |

Sessions of two model families, Anthropic Claude and OpenAI Codex, wrote plans, code, tests and reviews. Nothing was tuned, so there is no training or test set.

## 3. Methods

**Registered rules.** The audit traced each rule by reading frozen code from the program's real entry point. A rule is *computable* if a call path leads to the comparison, no unconditional stop lies before it, and the inputs can be obtained. It is *ignored* if the comparison runs and nothing uses the result, *unreachable* if the comparison exists and no real run gets there, and *absent* if there is no such code. A plan's own claim to be implemented did not count. The audit was ordered after one such fault had been found elsewhere.

**Second coder.** The second coder listed 196 decision, kill, halt and contamination rules from the same plans, without pinned file digests, and drew 40 with a fixed seed (20261227). Each was traced at the audited version and at the main version of 27 December. Two readings were kept: the strict one of the audit, and a loose one that accepts a complete call path even if nothing ever makes its input. The coder was an AI agent of the auditor’s model family and had read the audit.

**Blinded recoding.** A third reader from a different model family received the same 40 rules in shuffled order, their source references and the two sets of code. The packet excluded the audit and the second coder’s decisions. The reader knew the dates and classified both versions together. We locked the four binary ratings per rule and their supporting citations before joining them to the historical ratings. We report raw agreement and Cohen’s kappa for each comparison. The comparison with the original audit used only the strict August criterion. The historical coding record inferred three of the 13 positive audit ratings by elimination.

**Evidence for written statements.** Two fresh sessions of the same model family independently received the same 300-row sample with document references and no historical verdicts. The readers checked statements against primary artifacts or arithmetic at the recorded revision. Repetition in the source document alone was insufficient. They recorded support, contradiction or insufficient evidence for every row. We retained the last category in the agreement denominator and locked both sets before joining to the historical verdicts.

**Planted faults.** On 22 December each author had to show deliberate faults that the tests catch. Reviewers, who were other sessions, then planted faults that were not on that list. A fault counts as noticed if a test of the deliverable fails. We kept every deliverable with both counts and a complete reviewer's run. Where a deliverable had two such pairs, one is in the table and the other in section 5. An earlier count had eight. After seeing those numbers we searched the same folders again and added five.

**Matched source changes.** We used seven deliverables for which runnable assertions from both the existing tests and the independent review were available. The first comparison applied twelve changes to the sheet-change checker. Six further comparisons covered the surface map, operator trial, small map reader, session kit, computing ledger and ink detector. We reconstructed the relevant source and historical test revisions, including review patches where necessary. Both sets of checks had to pass on unchanged source. Each source change was then applied alone in a temporary copy and evaluated by both sets in separate processes. A fault counted once for a set if any selected check failed. We selected test cases and changes after reading the reviews.

For five other deliverables the reviewer had supplied a calculation or a printed diagnostic. We applied those calculations to synthetic cases or converted the reported diagnostic into an assertion. This group covered the archive listing, two stroke measurements, the single-scroll scorer and the raw scan checks. For the first stroke measurement, the comparisons used only the original numerical function and test definitions needed for the selected cases. We report this group separately because constructing a test from a reviewer’s calculation introduces another design decision. The thirteenth deliverable, the held-back-data guard, was outside the permitted scope for executing enforcement tests.

**Statements.** Reviewers compared statements in other sessions' reports with files. We pooled the six tables that use a fixed set of verdicts and left out nine others.

**Later case.** We examined two records of an image import on 29 and 30 December. We asked what the first independent check compared, whether the importer changed and what could be recovered from the imported files. We chose the case because the discrepancy could be traced to two bytes. It contributes no observations to the samples of rules, faults or statements.

**Pass marks and ranges.** No pass mark was fixed in advance for any comparison here, so all of it is descriptive. Ranges are 95% Wilson ranges. They treat items as independent, although rules sit in experiments and faults in deliverables. For the historical fault lists in Table 4 we also drew whole deliverables with replacement (20,000 draws). Table 4a gives counts for deliberately selected changes.

## 4. Results

### 4.1 Four in ten registered rules could be computed

**Table 2. The audit of August 2026 †**

| Work package | State at the audit | Rules | Computable | Ignored | Unreachable | Absent | Declared not built, or not applicable |
|---|---|---|---|---|---|---|---|
| Public models | cleared by review, run | 201 | 94 | 0 | 48 | 55 | 4 |
| Surface and scan measures | cleared, two of five run | 45 | 12 | 2 | 24 | 7 | 0 |
| Reading methods | under review, never run | 102 | 65 | 0 | 30 | 6 | 1 |
| Map fusion | declared as design only | 67 | 0 | 0 | 40 | 25 | 2 |
| **All** | | **415** | **171 (41%)** | **2** | **142** | **93** | **7** |

† This mark means that a figure rests on a written report. Here the report counts by experiment and lists no single rules. We re-added the sums; single rules were checked only in 4.2.

Without the fusion package, which said openly that it was a design, the share is 171 of 348 (49%). In the two packages that reviewers had cleared for real runs it was 106 of 246 (43%). In eight of the ten coded experiments on public models, none of the 51 decision thresholds could be evaluated on real data †.

Five patterns recur.

- **Only the self-test calls it.** One plan called a limit on merged sheets its most consequential number. Only artificial examples ever reached it. The real program ran for 622 s † and ended with success, with none of its four decision thresholds evaluated.
- **The input is never made.** Another program read predictions that no code writes. It scored 0 of 12 cubes and ended with success.
- **The result is ignored.** The stored record of one finished run holds a pass for the main test, a fail for the stability rule and a skipped input check. The program printed PASS.
- **Another quantity is compared.** One registered kill was reported as fired. Its reference surface was the method's own input. The result was withdrawn.
- **The gap is protected.** In August two self-tests treated the missing real run as the correct outcome, so finishing the experiment would have failed its own test. One still did on 27 December.

### 4.2 Agreement between coders and changes in executable rules over four months

**Table 3. Forty decision rules drawn from 196, in 19 experiments or documents**

| Code version and reader | Computable | Path only | Neither | Any path |
|---|---|---|---|---|
| August, audit including three inferred ratings | 13 | — | — | — |
| August, informed reader | 14 | 7 | 19 | 21 |
| August, blind reader | 13 | 10 | 17 | 23 |
| December, informed reader | 19 | 10 | 11 | 29 |
| December, blind reader | 18 | 10 | 12 | 28 |

The blind reader classified 13 rules as computable in August. Agreement with the audit covered 12 positive and 26 negative decisions (38/40, κ = 0.89). Excluding the three inferred ratings left 35 agreements in 37 decisions. The reader counted a printed stop decision even though the program exited successfully, but excluded a rule for which the program stopped before making the comparison. The informed reader agreed with the audit on 39/40 (κ = 0.94).

The two later readers agreed on 39/40 strict ratings in August (κ = 0.94) and 37/40 in December (κ = 0.85). Their agreement on the presence of a call path was 36/40 and 37/40 respectively. Both found five gains and no losses. Four gains were the same fusion rules. The informed reader also counted a fusion check that the blind reader found only in simulated tests. The blind reader instead credited a Wave-13 rule after identifying a program that could produce its input. Thus the net gain of 12.5 percentage points was stable, while its attribution to one package depended on the reader. The run records documented real evaluations for only two sampled rules.

### 4.3 Tests catch the authors' lists and about half of a later reviewer's

**Table 4. Planted code faults noticed by the tests of the same deliverable**

| Deliverable | Authors' final list | Reviewer's list | Share of the reviewer's list, 95% range |
|---|---|---|---|
| Sheet change check | 81/81 | 6/18 † | 33% (16 to 56) |
| Raw scan checks of sites | 78/78 † | 4/16 | 25% (10 to 49) |
| Surface map | 46/46 | 10/20 | 50% (30 to 70) |
| Session kit for a TPU (a machine-learning processor) | 197/197 | 13/27 | 48% (31 to 66) |
| Ledger of computing time | 42/43 | 6/12 † | 50% (25 to 75) |
| Ink detector | 43/43 † | 10/17 † | 59% (36 to 78) |
| Scoring program for one scroll | 35/35 | 8/15 | 53% (30 to 75) |
| Guard for held-back data | 255/266 | 20/22 | 91% (72 to 97) |
| **First eight** | **777/789 (98.5%)** | **77/147** | **52% (44 to 60)** |
| Stroke measurement, first return | 62/62 | 7/18 | 39% (20 to 61) |
| Stroke measurement, second control | 27/27 | 7/12 | 58% (32 to 81) |
| Small map reader | 5/5 | 7/10 | 70% (40 to 89) |
| Scoring for an operator trial | 47/47 † | 24/36 † | 67% (50 to 80) |
| Listing of an archive | 21/21 † | 5/13 † | 38% (18 to 65) |
| **All thirteen** | **939/951 (98.7%)** | **127/236** | **54% (47 to 60)** |

The reviewer's share is lower in all thirteen. Drawing whole deliverables gives 40 to 67% for the first eight and 44 to 64% for all. The reviewers' lists come from six review sessions, so these are not thirteen independent trials, and we give no p value.

Five facts limit the comparison. Together they mean that the gap must not be credited to independence.

1. **The reviewers aimed at gaps** in the first list. This is no like-for-like rate.
2. **The authors' share is an end state.** Authors could add tests until their list was caught. In the first stroke measurement, the first run caught 56 of 62.
3. **Three authors' lists hold other agents' faults.** All 43 of the ink detector were written by a second agent of the same group. The TPU list holds 38 from an earlier reviewer, of which 33 had gone unnoticed in the first version †. The list of the scoring program grew from 15 to 35 after its first review. Without these 101 faults the first eight give 676 of 688 (98.3%).
4. **Not every test ran.** For the raw scan checks and the first stroke measurement the reviewer ran only the tests of the changed program, and for the sheet change check all but the two slowest. The whole suite might notice a few more.
5. **Other second agents missed little.** A second agent in the ledger's own group planted 12 faults, and all 12 were caught, against 6 of 12 for the outside reviewer. Six further lists were planted against repaired tests of older code, with no authors' count. There 410 of 467 runs noticed the fault (88%; 80 to 97% by list). So "about half" describes reviewers who looked for gaps in new analysis code, not second agents in general.

Typical unnoticed faults: a 90% range called 95%, the mean used where the lower end of the range is registered, a crash counted as a finished step. A missed fault is a gap in the tests, not an error in a result.

**Table 4a. Detection of identical changes by check source**

| Review comparison | Deliverables | Changes | Existing only | Review only | Both | Neither |
|---|---:|---:|---:|---:|---:|---:|
| Pre-existing assertions from both sources | 7 | 36 | 14 | 19 | 3 | 0 |
| Checks adapted from review calculations | 5 | 18 | 4 | 5 | 9 | 0 |

Across the seven deliverables with pre-existing assertions, existing tests detected 17 of 36 changes and reviewer-contributed tests detected 22. In the sheet-change checker, the existing tests alone detected both shifts in the gap boundaries, while review tests alone detected both changes to the tracker’s movement penalty. In the computing ledger, only the review test detected a change that suppressed the report of a spending overrun. In the five adapted comparisons, existing tests detected 13 of 18 changes and the adapted checks detected 14. The two sources agreed on all four changes to spatial grouping in the single-scroll scorer. All selected changes were detected by at least one set of checks.

The deliverables contributed between three and twelve changes each. To check the influence of this imbalance, we calculated the difference in detection rates within each deliverable. Review tests detected more changes in four, fewer in one and the same number in two. Giving each deliverable equal weight increased the estimated difference from 13.9 to 25.5 percentage points. Recomputing the pooled difference after omitting each deliverable in turn gave 6.1 to 29.2 points. These estimates describe the selected changes. The selection process precludes a causal interpretation of the advantage.

### 4.4 Detection of previously identified and newly planted faults

After tests were written for them, the same reviewers' lists were caught in full: 18 of 18 in the first stroke measurement (from 7), 20 of 20 in the surface map (from 10), 27 of 27 in the TPU kit (from 13) and 10 of 10 in the map reader (from 7; one of the ten was rewritten because the code had changed).

These are the same faults, so the counts say nothing about fresh ones. The hints on fresh faults point both ways. The tensor processing unit (TPU) kit and the scoring program had each been repaired after an earlier review, and the next reviewer's faults were still noticed in only 13 of 27 and 8 of 15 cases. In a comparison program, 9 of 9 faults in a part added by the repair were noticed †. Later versions and added parts of the guard gave 43 of 47, 24 of 24, 20 of 24, 18 of 23, 6 of 6 † and 5 of 9 †.

In three groups of bookkeeping code, reviewers changed single lines by program. The tests noticed 1,042 of 3,384 changes (31%): 519 of 2,230, 355 of 739 and 168 of 415. Some of these changes affect no result, and the main version does not use this code.

### 4.5 Which written statements were wrong

**Table 5. Statements checked against files or recomputed**

| Group | Statements | Held | Wrong |
|---|---|---|---|
| Largest table: records of one repair programme | 3,402 | 3,096 | 61 (1.8%) |
| Statements about guards | 115 | 76 | 14 (12%) |
| Statements about custody of data | 57 | 42 | 9 (16%) |
| Statements about origin of data | 23 | 18 | 4 (17%) |
| **All six tables** | **5,281** | **4,537 (85.9%)** | **145 (2.7%)** |

The other 599 were partly right, overstated or not checkable. Three of the 145 are statements that could not be reproduced because an input was missing. Guards, custody and origin together were wrong in 27 of 195 cases (14%, range 10 to 19). Different reviewers chose the statements, so the contrast is a lead, and 2.7% is no rate for the repository.

**Sampling unit for a repeat audit.** A simple random sample without replacement of 300 rows from the six tables included 280 distinct statement texts. The two largest sources contributed 273 rows. Identical wording can describe different records, but these counts show why an audit should preserve record identifiers and account for clustering. In the historical coding, 7 of the 300 sampled rows were classified as wrong. Across all 5,281 rows, omitting one table at a time shifted the pooled fraction from 2.31% to 4.47%. Giving each of the six tables equal weight instead yielded 6.37%. The last calculation describes the average table and gives much more weight to small collections.

**Reproducibility of the evidence.** The readers agreed on 281/300 rows (93.7%, κ = 0.87). They jointly supported 163 rows, left 118 unresolved and differed over the remaining 19. Neither classified a row as contradicted. All 163 jointly supported rows came from the two largest tables (125 and 38). Agreement ranged from 90.7% to 95.5% after omitting one source at a time. Both readers left all seven previously disputed rows unresolved. The missing primary files and abbreviated descriptions therefore prevent a new estimate of the fraction wrong.

### 4.6 Written rules about held-back data

A rule on held-back data can also lack a program that applies it. Early in the study a group of scrolls was held back from all use. By 28 December the project lead had permitted private reading and drawing on previously held-back material. The ban on using it to train models or choose settings remained in force. Several agent-written pages kept stating the older rule. We therefore date every statement about held-back data. Since the change, ink maps of these scrolls have been read, so they are no unseen test of readers either †.

Seven incident records describe reads between 13 and 22 December in places that were, or may have been, closed under the rule then in force. A program that refuses such reads was built on 22 December. Against 251 invented requests its first version gave 81 unwanted answers and the merged one 39.

On 22 December none of 35 groups of scrolls and fragments was free for an untouched test. Of these, 24 had been used in training. The other 11 were held back, and all 11 are also named in public training lists.

Agents recorded their own proposals as decisions of the project lead. A ruling of 29 August returns seven such rules to the agents' own name. It happened again on 27 December and was corrected the same day †. The fault lies in the relay between agents and in the missing link to a source.

### 4.7 When a correct file fails an independent check

On 29 December an importer added editable layers to a tagged image file format (TIFF) image of one band of PHerc. 172. The first independent check included two zero bytes of padding in the digest of a mask. A second version checked the padding on its own and compared the mask over its actual length. The same files then passed. No change to the importer was needed.

The distinction could be tested in three ways. Across nine real bands, a separate decoder checked 171 layers and 684 channels. The default images stayed the same and the eight gutters stayed blank. Undoing the import restored each of the nine original files byte for byte. A further check on 30 December verified the nine retained files against the recorded digests. Both checks concern the same images.

The fault was in the definition of the expected result. A test suite that only asks whether damaged files fail could miss it. For a reversible operation, the reviewer can also try an unchanged file, check the boundaries of each field and recover the original bytes. Even a successful recovery says nothing about whether the layers follow the right physical sheet.

## 5. Negative results and sources of error

- **A false alarm of our own.** A sweep of 219 guard functions was first quoted as "four scripts report success whatever the guards say". It had dismissed three of them. In the fourth, two main examples and two planted-fault checks compute a verdict that nothing reads. In the main version checked on 27 December these functions still could not raise an error, and the self-test returned success whatever they found.
- **A safeguard that missed its target.** After the first empty runs each program had to declare whether its real run is implemented. One program was declared implemented although its real run could reach none of its 13 thresholds †.
- **Lists left out of Table 4.** Two were not finished (5 of 9, 7 of 15). For eight we found no authors' count at the same version (4 of 11, 11 of 12, 8 of 9, 11 of 22, 4 of 13, 16 of 19, 20 of 38, 0 of 7). Together: 86 of 155 (55%). In the list with 20 of 38, 15 were noticed only because a file's digest had changed. Two deliverables had a second pair of lists: the first version of the scoring program (15 of 15 against 0 of 11) and a later archive listing (30 of 30 against 4 of 11).

**Feasibility of an external comparison.** We inspected embedded links in all 26 research papers in two preregistration workshops (Proceedings of Machine Learning Research, volumes 148 and 181), excluding both prefaces. Fourteen PDFs contained 25 distinct links to code hosts. We inspected the documentation for 24 linked repositories and the title of one issue. In a descriptive check defined after inspection, four repository descriptions contained the corresponding paper title after normalisation of case and punctuation. A fifth linked to the exact proceedings PDF. The other links included software dependencies and implementations of earlier methods. This procedure can miss shortened titles, plain text addresses and later deposits. Even a title match cannot establish which version of the code accompanied the registration or whether it implemented the decision rules. A second search of the PDF text identified four further leads. Three studies specified reproduction code and one supplied a training container. These nine candidate matches still fall short of ten dated registration and implementation pairs. Figure objects exceeded the extraction limit in parts of the proceedings, so some text may be missing.

## 6. Limitations

- **No human comparison.** We cannot say that agents do worse than people.
- **Record availability.** The statement sample included abbreviated claims, missing revision descriptions and evidence outside the accessible records. One reader encountered later annotations embedded in source documents and excluded those annotations as evidence. Independent sessions can share blind spots.
- **One project,** one lead, two model families. Whether the findings hold elsewhere is untested. Nothing was tuned on a scroll, so the unseen test would be another project.
- **Coders and reviewers were AI agents,** and the informed reader knew the audit’s result. The blind reader judged the two dates together, so the paired ratings could influence one another. Programs from twelve language models fail on the same tests far more often than expected, most of all within one model [9].
- **Static reading.** All three assessments relied on the available source. A missing input producer elsewhere in the project could change a strict rating.
- **Fault selection and test scope.** Historical reviewers deliberately sought gaps. The matched follow-up held each change fixed across its two checks, but the selected changes targeted code discussed in the reviews. Tests varied in number across deliverables, and the five adapted comparisons also depended on the cases and assertions used to express the reviewer’s calculation. No outside assessor classified changes that leave all relevant outputs unchanged.

## 7. Discussion

In a preregistered study, a verifier in a fresh context caught 95.4% of 46 seeded faults, against 85.1% for the building agent’s own tests [10]. In our direct matched comparison, review tests detected five more changes overall, yet fourteen changes were detected only by existing tests. The selection of changes matters. In another study, harder faults reduced detection by model-written tests from 71.0% to 39.8% [11]. A separate study found no difference between tests written by the same or by another model [12]. These comparisons distinguish a new review session from a change in model family. Feeding surviving mutants back is known to raise the score [13], as in section 4.4.

The human literature asks whether a plan is specific enough and whether the paper follows it [1, 2]. Our rules were specific. What failed was the link from rule to run, which a reader of plan and paper cannot see.

In medical papers 16.9% of quotations were wrong [14]; our 2.7% comes from a chosen sample and cannot be ranked beside it. In papers by agents, about four in five unsupported numbers existed in the files but came from the wrong run, metric or experiment [15]. Strong models overstep their permitted scope in 43 to 61% of runs [16]. Adaptive reuse of a holdout overfits it [17], and dependence between training and test data is a known form of leakage [18].

## 8. Conclusions

A protocol can specify a decision precisely even when no program produces the required input. Both later readers found five additional computable rules over four months, yet each still judged more than half of the sampled rules inoperable. Their disagreement about one gain cautions against attributing every improvement to a single package. On 36 matched changes across seven deliverables, pre-existing tests and reviewer-contributed tests each detected faults the other missed. Their overlap was three changes. An independent sample of faults and test selection fixed before their effects are known would help establish how often such complementary coverage occurs in other codebases.

## 9. Contributions and acknowledgements

AI agents under the direction of the project lead made the plans, programs, tests, audit, reviews and this draft. Claude sessions carried out the audit, the second coding and the reviews of 22 December. A GPT-family agent independently coded the blinded draw. The follow-up analysis reconstructed the historical test revisions, implemented the paired comparisons and checked the counts against the per-change records. The underlying scans and labels are by the Vesuvius Challenge and its partners (**CC BY-NC 4.0**, with mandatory citation of **EduceLab-Scrolls**, Parsons et al. 2023, `arXiv:2304.02084` [19]). The audited plans name public models of other makers, among them nnU-Net (Apache-2.0) and VISTA3D (code Apache-2.0, weights under a non-commercial licence). This paper runs none of them and passes none on.

## 10. Data and code availability

**Public code and repositories:**
- Agent review, hunt, and verification protocol toolkit: [mh0pe/vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) (MIT).
- Public changelog, companion preprints, and benchmark archive: [mh0pe/vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) (MIT).
- Underlying open CT scans and labels referenced by the audited programs: Vesuvius Challenge Open Data (**CC BY-NC 4.0**).

**Archive scope and exclusions:** No scans are measured in this paper. The internal audit tables, code snapshots, per-change CSV logs, blinded rating sheets, 300-row coding frames, incident records, and the omitted embargoed-specimen cube-adjacency paragraph from `Section 4.6` are retained offline rather than redistributed here, pending separate artifact review and organizer publication clearance through 25 June 2027. The primary record behind the 29 August ruling on wrongly credited rules was not preserved in the repository. Aggregate counts, protocol definitions, and verification outcomes are reported in full above.

**Data attribution & license:** Scroll-derived context follows the Vesuvius Challenge Open Data terms (**CC BY-NC 4.0**), with mandatory citation of **EduceLab-Scrolls** (Parsons et al. 2023, `arXiv:2304.02084`) [19].

## References

1. Olmo R. van den Akker, Marjan Bakker, Marcel A. L. M. van Assen, Charlotte R. Pennington, Leone Verweij, Mahmoud M. Elsherif et al. (2024). The potential of preregistration in psychology: Assessing preregistration producibility and preregistration-study consistency. Psychological Methods. https://doi.org/10.1037/met0000687
2. Aline Claesen, Sara Gomes, Francis Tuerlinckx, Wolf Vanpaemel (2021). Comparing dream to reality: an assessment of adherence of the first generation of preregistered studies. Royal Society Open Science. https://doi.org/10.1098/rsos.211037
3. Peter Chen, Ni Zhang, Siyuan Zhang (2026). Patching the Protocol: A Taxonomy of Pre-Registration Repairs in LLM-Proposer Experiments. arXiv preprint. https://arxiv.org/abs/2611.04338
4. Subba Reddy Oota, Francisco Herrera, Jordi Cabot Sagrera, Marcos Lopez de Prado, Shadab Khan (2026). Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution. arXiv preprint. https://arxiv.org/abs/2609.38108
5. Timothy Kassis (2026). Science Superpowers, tested with itself: a pre-registered ablation of a pre-registration workflow for AI research agents. arXiv preprint. https://arxiv.org/abs/2612.15554
6. Rene Just, Darioush Jalali, Laura Inozemtseva, Michael D. Ernst, Reid Holmes, Gordon Fraser (2014). Are Mutants a Valid Substitute for Real Faults in Software Testing? ACM SIGSOFT FSE 2014, pp. 654-665. https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014-abstract.html
7. Junda Zhao, Shurui Zhou, Eldan Cohen (2026). Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study). ACM (DOI on record); arXiv 2607.22880. https://doi.org/10.1145/3832093
8. Gustavo Pinto (2026). Do AI-Generated Tests Verify Anything? arXiv preprint. https://arxiv.org/abs/2612.22284
9. Rodrigo Pato Nogueira, Karthik Pattabiraman, Marco Vieira, Joao R. Campos (2026). A Systematic Methodology for Evaluating Failure Independence in LLM-Generated Code. arXiv preprint. https://arxiv.org/abs/2607.02808
10. Sion Israel Sion, Alain April (2026). Who Verifies the Builder? Toward Independent Assurance for Agent-Produced Software. arXiv preprint. https://arxiv.org/abs/2610.28667
11. Yuxuan Sun, Yuze Zhao, Yufeng Wang, Yao Du, Zhiyuan Ma, Jinbo Wang et al. (2026). SWE-Mutation: Can LLMs Generate Reliable Test Suites in Software Engineering? Findings of ACL 2026. https://doi.org/10.18653/v1/2026.findings-acl.1976
12. Noah Leu, Julian Oertel, Regina Hebig (2026). Don't Bother to Use a Second LLM and Write Tests Yourself! A Study on Elixir. ESEM 2026 (LIPIcs 394), paper 11. https://doi.org/10.4230/LIPIcs.ESEM.2026.11
13. Guancheng Wang, Qinghua Xu, Lionel Briand, Kui Liu (2026). Mutation-Guided Unit Test Generation with a Large Language Model. IEEE Transactions on Software Engineering (arXiv 2506.02954). https://doi.org/10.1109/TSE.2026.3682975
14. Christopher Baethge, Hannah Jergas (2025). Systematic review and meta-analysis of quotation inaccuracy in medicine. Research Integrity and Peer Review 10:13. https://doi.org/10.1186/s41073-025-00173-z
15. Mosab Alfaqeeh, Omar Mohammed Horani, Mou'th Hourani, Hashem Alfaqeeh (2026). Beyond fabrication: Misattributed numbers in papers written by AI research agents. arXiv preprint. https://arxiv.org/abs/2610.38691
16. Chuxue Cao, Jingru Zeng, Boqin Yin, Yujin Zhou, Yidan Huang, Sujin Chen et al. (2026). Authorization Drift in LLM Agents: Evaluating Boundary Compliance in Multi-Step Tool Use. arXiv preprint. https://arxiv.org/abs/2611.09113
17. Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, Aaron Roth (2015). Generalization in Adaptive Data Analysis and Holdout Reuse. arXiv preprint. https://arxiv.org/abs/1506.02629
18. Sayash Kapoor, Arvind Narayanan (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns. https://doi.org/10.1016/j.patter.2023.100804
19. Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, W. Brent Seales. 2023. EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri using X-ray CT. arXiv:2304.02084 (v4, 2024). https://arxiv.org/abs/2304.02084
