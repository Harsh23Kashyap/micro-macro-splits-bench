# Paper selection

Checked 2026-12-02. Speed-first selection: at most two candidates, and the first that passes the feasibility gate is taken. Candidate 1 passed, so candidate 2 was listed but not gated.

## Candidate 1: Micro vs. Macro Averaging for Link Prediction Evaluation in Knowledge Graphs

- Venue and year: CIKM 2026 (Proceedings of the 35th ACM International Conference on Information and Knowledge Management), pages 8336 to 8342, published 2026-11-06.
- Authors: Lydia Klecan (first author) and Carlos R. Rivero (last author, 2 of 2). Both list Rochester Institute of Technology in the paper and in OpenAlex.
- Open access: https://doi.org/10.1145/3799682.3840137, licensed CC BY 4.0 (stated on page 1).
- Code: https://github.com/crrivero/cikm26 at commit b0cae5fb679cf7627d269abe5ba140d29aeed649. No LICENSE file in the repository, so the code is read only in private/ and the counting logic will be reimplemented.
- Data: the benchmark splits in https://github.com/nari97/AugmentedKGE/tree/master/Datasets at commit 3159d9030fdc3d82586980f43afff2344e41c963. That repository has no LICENSE file either; the splits are the standard public benchmarks (FB15K-237, WN18RR and others) and stay in the shared cache, not in public files. Per-model rank files are on a Google Drive folder named in the README (size not checked).
- Feasibility gate:
  - Authorship: pass (last author, RIT affiliation on the paper).
  - Access: pass (CC BY 4.0 PDF, 8 pages).
  - Artifact: partial. Python scripts exist but carry no license; the query counting in Table 1 is about 30 lines and reimplements cleanly in Python with no third-party packages.
  - Data: pass for Table 1 (public split files, 11 MB for two datasets). The model rank files for Figures 7 to 10 are unverified.
  - Compute fit: pass. A preflight count on FB15K-237 and WN18RR took seconds on the laptop CPU and gave 40,932 micro and 22,850 macro queries with 21.4% non-singleton for FB15K-237, and 6,268 micro and 5,716 macro with 5.2% for WN18RR, matching Table 1 (40,932, 22,850, 21%; 6,268, 5,716, 5%). Label: authored diagnostic.
  - Scale: full scale. The effect (micro query counts exceed macro counts, non-singleton share between 5% and 29%) is a property of the split files, so no downscaling is needed.
- Substance scores:
  - Scientific value 22 of 30: an evaluation-protocol question that changes how link prediction results are read.
  - Centrality 23 of 25: his newest paper, in his main area (knowledge graphs, link prediction evaluation).
  - Headroom 15 of 20: the paper's future work says it does not isolate averaging from the change of evaluation unit and asks for splits that preserve answer multiplicity, both testable on the split files alone.
  - Scale invariance 14 of 15: counts are exact at full scale.
  - Application and fit 8 of 10: a released benchmark with a Python count result, as preferred for data management work.
  - Total 82 of 100.

## Candidate 2: Using Model Calibration to Evaluate Link Prediction in Knowledge Graphs

- Venue and year: The Web Conference (WWW) 2024, https://doi.org/10.1145/3589334.3645506.
- Authors: Aishwarya Rao, Narayanan Asuri Krishnan, Carlos R. Rivero (last author, 3 of 3), all Rochester Institute of Technology (OpenAlex).
- Code: https://github.com/nari97/WWW2024_Model_Calibration (license not checked).
- Feasibility gate: not run, because candidate 1 passed first.

## Chosen paper

Chosen paper: Micro vs. Macro Averaging for Link Prediction Evaluation in Knowledge Graphs (CIKM 2026). It passed every gate item needed for its dataset analysis, its Table 1 counts reproduce in seconds from public split files, and it is the professor's most recent paper. The primary reproduction target is Table 1 (micro and macro query counts and non-singleton share) for the datasets whose splits are in the public repository; Figures 7 to 10 depend on rank files that were not checked and are unrun.
