# Protocol: is the non-singleton share of a benchmark test split set by the graph and the test fraction?

## Status at registration

UNRUN; locally frozen on 2026-12-02 by `python3 -m prt seal`. The development slice (FB15K-237, WN18RR) was used before the seal for the baseline recount and the discriminating-power check; no evaluation dataset had been downloaded or read (results/exposure-ledger.md).

## Question

Klecan and Rivero (CIKM 2026) report that 5% to 29% of macro queries in nine link prediction test splits have more than one correct answer. Does a uniform random resplit of the same size give the same share, so that the share follows from the full graph's answer multiplicities and the test fraction?

## Hypothesis

Mechanism: under uniform sampling of n test triples from N pooled triples, a macro key with d answers in the pool appears in the test set with a hypergeometric number of answers, so the expected non-singleton share depends only on the pool's multiplicity distribution and n.

- H1: on each evaluation dataset, the official share is within 1 percentage point of the random-resplit null mean.
- H2: on some datasets the official share is more than 1 point from the null mean and outside the null range, so the benchmark's construction changed multiplicity.

## Data

AugmentedKGE Datasets folder at commit 3159d9030fdc3d82586980f43afff2344e41c963, files train2id.txt, valid2id.txt and test2id.txt (OpenKE layout: head, tail, relation). The pool is the concatenation of the three splits; the official test split is test2id.txt. The runner records the sha256 of every file it reads.

## Evaluation cohort

Fixed rule: the seven Table 1 datasets other than the development slice, in this order: FB13, FB15K, WN18, BioKG, Hetionet, NELL-995, YAGO3-10. All seven are used; none is dropped after viewing. Development slice, used before the seal only: FB15K-237 and WN18RR (seeds 0 to 19).

## Methods

1. Recount Table 1 for each dataset (src/kgsplit.py `counts`).
2. Null: 50 uniform resplits per dataset (`random.Random(seed).sample(pool, n_test)`, seeds 1000 to 1049), recording the non-singleton share of each.
3. Mechanism check: the closed-form hypergeometric expectation (`expected_share`, ratio of expected non-singleton keys to expected macro keys) must agree with the Monte Carlo null mean within 0.3 points.
4. Classify each dataset with `classify`, margin 0.01: equivalent if |official minus null mean| is at most 1 point; below or above if outside the margin and outside the null minimum to maximum; otherwise inconclusive.

Runner: scripts/run_extension.py. It refuses to start without an intact seal, refuses to overwrite results/extension/primary.json, and writes progress to results/extension/progress.jsonl.

## Control

The uniform random resplit of the same pool at the same test size. It sees exactly what the benchmark builders had (all triples, the test size) and nothing else, so it is the strongest equally informed alternative for this question.

## Primary endpoint

Number of the 7 evaluation datasets classified equivalent. Target for H1: at least 6 of 7. H2 is supported if at least 2 of 7 are below or above. Anything else is a mixed result, reported per dataset.

## Analysis plan

- Independent unit: the dataset (7). Within a dataset the null unit is the resplit seed (50); seeds are independent draws, with no clustering beyond the dataset.
- Minimum detectable effect: the margin is 1 point, the resolution of Table 1's whole-percent shares, fixed after seeing the development deltas (0.82 points on FB15K-237, 0.16 points on WN18RR); this ordering is stated here so readers can weigh it. On the development slice the null standard deviation was 0.24 and 0.25 points over 20 seeds, so with 50 seeds the standard error of the null mean is about 0.035 points, below one tenth of the margin. The smallest seed count that clears that floor is 7 (0.25 divided by the square root of 7 is 0.094); 50 is used so the null range spans about plus or minus 2.3 standard deviations.
- Discordant-pair floor: not applicable (no paired binary outcomes).
- Equivalence margin for a tie: 1 point absolute.
- Inconclusive: official share outside the margin but inside the null range, which happens only if a dataset's null spread exceeds 1 point.
- Seeds: 1000 to 1049, Python `random.Random`.

## Secondary measures

- Table 1 recount match per evaluation dataset (triples, micro, macro, rounded share).
- Delta in points and its sign per dataset.
- Per dataset seconds.

## Costs

Development run: 0.73 s for two datasets with 20 seeds. Evaluation estimate: under 5 minutes CPU, under 1 GB memory, about 230 MB of cache for the seven folders. Run through `python3 -m prt heavy`.

## Rerun tolerance

The computation is deterministic for fixed seeds and inputs: a clean rerun must give identical counts and shares (difference 0). A difference in any classification is a rerun failure.

## Failure handling

- Missing split files: the runner stops before computing anything; fetch them and rerun with no change to code.
- A Table 1 mismatch on an evaluation dataset is reported as found and does not stop the run; the classification still uses the files as published.
- Mechanism check failures are reported per dataset; if any fails, H1 is not claimed for that dataset.
- Any code change after the seal is an AMENDMENT-1.md with a new results directory; the first results are kept.

## Validation scope

What this can show: whether published split shares match uniform resplits of the same size. What it cannot show: whether model scores change under resplitting (no models are trained or evaluated), or why a split differs (the construction steps of each benchmark are not reproduced).

## Unrun

- Fetching the evaluation folders: `cd <workspace>/cache/repos/AugmentedKGE && git sparse-checkout add Datasets/FB13 Datasets/FB15K Datasets/WN18 Datasets/BioKG Datasets/Hetionet Datasets/NELL-995 Datasets/YAGO3-10`
- The sealed extension: `cd <workspace>/toolkit && python3 -m prt heavy -- python3 ./scripts/run_extension.py`
- Figures 7 to 10 (model scores): rank files on the authors' Google Drive, not checked.
