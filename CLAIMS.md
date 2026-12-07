# Claims

Every sentence and number intended for the site or the email, with its evidence label and pointer. Pointers are JSON pointers into files in this package.

## C1

On 6 of 7 evaluation datasets the official test split's non-singleton share is within 1 percentage point of the mean of 50 uniform random resplits of the same pool at the same test size.

- Label: actual local execution
- Evidence: results/extension/primary.json#/summary/equivalent, results/extension/primary.json#/summary/datasets, results/extension/primary.json#/margin, results/extension/primary.json#/seeds
- Display values: 6, 7, 1, 50

## C2

The one exception is BioKG: 29.25% official (1,965 of 6,719 macro queries) against a resplit mean of 27.78% (range 26.83% to 28.94% over 50 seeds), a difference of 1.47 points.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/3/official, results/extension/primary.json#/rows/3/counts, results/extension/primary.json#/rows/3/null, results/extension/primary.json#/rows/3/delta_pp, results/extension/primary.json#/rows/3/class
- Display values: 29.25%, 1,965, 6,719, 27.78%, 26.83%, 28.94%, 50, 1.47

## C3

H2 needed at least 2 of 7 datasets outside the margin, so it is not supported.

- Label: actual local execution
- Evidence: results/extension/primary.json#/summary/above, results/extension/primary.json#/summary/below
- Display values: 2, 7

## C4

A closed-form hypergeometric expectation agreed with the resplit mean within 0.3 points on 7 of 7 datasets (largest gap 0.10 points, on BioKG).

- Label: actual local execution
- Evidence: results/extension/primary.json#/summary/mechanism_ok, results/extension/primary.json#/rows/3/analytic, results/extension/primary.json#/rows/3/null/mean
- Display values: 0.3, 7, 0.10

## C5

FB13 is classed equivalent (difference 0.39 points, under the 1 point margin), but its official share of 6.98% lies above all 50 resplits (maximum 6.78%).

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/0/delta_pp, results/extension/primary.json#/rows/0/official, results/extension/primary.json#/rows/0/null/max
- Display values: 0.39, 1, 6.98%, 50, 6.78%

## C6

The Table 1 counts recounted from the public split files match the paper exactly on 8 of 9 datasets.

- Label: actual local execution
- Evidence: BASELINE_FIDELITY.md, results/extension/primary.json#/summary/table1_match
- Display values: 1, 8, 9

## C7

NELL-995 did not match Table 1: the published test2id.txt gives 154,213 triples, 7,984 micro and 4,994 macro queries; the paper reports 139,874, 4,536 and 3,012.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/5/pool, results/extension/primary.json#/rows/5/counts, results/extension/primary.json#/rows/5/table1_match, private/notes/reading-notes.md
- Display values: 1, 154,213, 7,984, 4,994, 139,874, 4,536, 3,012

## C8

A separately written validator recomputed every result from the raw split files and passed 88 of 88 checks, and rejected 8 of 8 planted corruptions.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/passed, results/extension-validation.json#/checks, results/extension-validation.json#/corruption_tests
- Display values: 88, 8

## C9

A clean rerun reproduced every count, share and classification with 0 differences.

- Label: clean rerun
- Evidence: results/rerun.json#/matched, results/rerun.json#/differences
- Display values: 0

## C10

No model was trained or scored, so this says nothing about whether model scores change under resplitting.

- Label: unrun
- Evidence: PROTOCOL.md
- Display values: none

## T1

FB13: official 6.98% (1,672 of 23,953), resplit mean 6.59% (6.37% to 6.78%), difference 0.39 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/0
- Display values: 6.98%, 1,672, 23,953, 6.59%, 6.37%, 6.78%, 0.39

## T2

FB15K: official 23.76% (15,920 of 67,016), resplit mean 23.72% (23.37% to 24.02%), difference 0.04 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/1
- Display values: 23.76%, 15,920, 67,016, 23.72%, 23.37%, 24.02%, 0.04

## T3

WN18: official 5.49% (496 of 9,028), resplit mean 5.44% (4.99% to 5.91%), difference 0.05 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/2
- Display values: 5.49%, 496, 9,028, 5.44%, 4.99%, 5.91%, 0.05

## T4

BioKG: official 29.25% (1,965 of 6,719), resplit mean 27.78% (26.83% to 28.94%), difference 1.47 points, above.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/3
- Display values: 29.25%, 1,965, 6,719, 27.78%, 26.83%, 28.94%, 1.47

## T5

Hetionet: official 13.57% (1,120 of 8,251), resplit mean 13.47% (12.60% to 14.05%), difference 0.11 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/4
- Display values: 13.57%, 1,120, 8,251, 13.47%, 12.60%, 14.05%, 0.11

## T6

NELL-995: official 9.81% (490 of 4,994), resplit mean 10.14% (9.54% to 10.75%), difference -0.33 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/5
- Display values: 9.81%, 490, 4,994, 10.14%, 9.54%, 10.75%, -0.33

## T7

YAGO3-10: official 9.05% (775 of 8,560), resplit mean 9.08% (8.42% to 9.59%), difference -0.03 points, equivalent.

- Label: actual local execution
- Evidence: results/extension/primary.json#/rows/6
- Display values: 9.05%, 775, 8,560, 9.08%, 8.42%, 9.59%, -0.03

