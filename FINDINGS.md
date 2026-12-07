# Findings

Paper: Klecan and Rivero, "Micro vs. Macro Averaging for Link Prediction Evaluation in Knowledge Graphs", CIKM 2026. Question tested here: is the share of macro queries with more than one correct answer (the non-singleton share) in a benchmark test split what a uniform random split of the same size would give?

## Primary result

On 6 of 7 evaluation datasets the official test split's non-singleton share is within 1 percentage point of the mean of 50 uniform random resplits of the same pool at the same test size. The preregistered H1 target was at least 6 of 7, so it is met. The one exception is BioKG: 29.25% official (1,965 of 6,719 macro queries) against a resplit mean of 27.78% (range 26.83% to 28.94% over 50 seeds), a difference of 1.47 points. H2 needed at least 2 of 7 datasets outside the margin, so it is not supported. Label: actual local execution, with a separately implemented local validation (88 of 88 checks passed) and a clean rerun (0 differences).

## Control beside it

The control is the uniform random resplit: all triples of train, valid and test pooled, then `random.Random(seed).sample` of the official test size, seeds 1000 to 1049.

| Dataset | Official share | Resplit mean (min to max, 50 seeds) | Difference, points | Class |
|---|---|---|---|---|
| FB13 | 6.98% (1,672 of 23,953) | 6.59% (6.37% to 6.78%) | 0.39 | equivalent |
| FB15K | 23.76% (15,920 of 67,016) | 23.72% (23.37% to 24.02%) | 0.04 | equivalent |
| WN18 | 5.49% (496 of 9,028) | 5.44% (4.99% to 5.91%) | 0.05 | equivalent |
| BioKG | 29.25% (1,965 of 6,719) | 27.78% (26.83% to 28.94%) | 1.47 | above |
| Hetionet | 13.57% (1,120 of 8,251) | 13.47% (12.60% to 14.05%) | 0.11 | equivalent |
| NELL-995 | 9.81% (490 of 4,994) | 10.14% (9.54% to 10.75%) | -0.33 | equivalent |
| YAGO3-10 | 9.05% (775 of 8,560) | 9.08% (8.42% to 9.59%) | -0.03 | equivalent |

A closed-form hypergeometric expectation agreed with the resplit mean within 0.3 points on 7 of 7 datasets (largest gap 0.10 points, on BioKG), so the resplit share follows from the pooled graph's answer counts and the test size alone.

FB13 is classed equivalent by the registered rule (difference 0.39 points, under the 1 point margin), but its official share lies above all 50 resplits. The difference is small in points and outside the null range, so a stricter rule would flag it.

## Baseline

The Table 1 counts recounted from the public split files match the paper exactly on 8 of 9 datasets (FB15K-237 and WN18RR on the development slice, 6 of the 7 evaluation datasets): triples, micro queries, macro queries and the rounded non-singleton share.

## What failed

- NELL-995 did not match Table 1. The published test2id.txt gives 154,213 triples, 7,984 micro and 4,994 macro queries; the paper reports 139,874, 4,536 and 3,012. The folder also holds files with new_ and resplit_ prefixes, and the paper's split may be one of those; this was not checked. The NELL-995 row above therefore describes the published test2id.txt, not the split behind the paper's Table 1.

## Limits

- Seven datasets is a small count; 6 of 7 does not establish that the pattern holds for other benchmarks.
- The 1 point margin was fixed after seeing the development deltas (0.82 and 0.16 points), and it matches the whole-percent resolution of Table 1. It is wide relative to the resplit spread on the large datasets (standard deviation 0.10 to 0.49 points).
- No model was trained or scored. This says nothing about whether model scores change under resplitting.
- Why BioKG's split has more non-singleton queries than chance is not known; its construction steps were not reproduced.
- Reading was at quick depth: 6 of 8 pages read, 2 skimmed.

## Unrun

- NELL-995 against new_test2id.txt or resplit_test2id.txt, which would need an AMENDMENT-1.md and a new results directory.
- Figures 7 to 10 (model scores): the authors' rank files on Google Drive were not checked.
- A clean rerun of the development scripts (scripts/baseline_table1.py, scripts/dev_power.py) and of the test suite.
