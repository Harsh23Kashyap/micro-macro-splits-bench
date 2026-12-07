# Substance

## What an expert learns

On 6 of 7 link prediction benchmarks the share of macro queries with more than one correct answer (5% to 29% in the paper) is what a uniform random test split of the same size gives, and follows from the pooled graph's answer counts and the test size; BioKG is the exception at 1.47 points above the resplit mean.

## Strongest objection

The 1 point equivalence margin was fixed after seeing the development deltas, and it is two to ten times the resplit standard deviation (0.10 to 0.49 points), so "equivalent" is a loose test: FB13 passes at 0.39 points while lying above all 50 resplits. With a margin tied to the null spread, FB13 would also count as a departure, and the H2 count (at least 2 of 7) would be reached; that rule was not registered. A second objection is that the NELL-995 row uses a split whose counts do not match the paper's Table 1.

## Auditor verdict

Accept. All 17 claims in claims.json resolve to their evidence and the displayed numbers match the evidence values; the validator (88 of 88 checks) and the clean rerun (0 differences) back the primary count of 6 of 7. The finding is narrow but real: the paper's multi-answer shares are mostly what a random split of the same size gives, with BioKG the one departure. The strongest objection above stands and is stated on the site and in FINDINGS.md: the 1 point margin was set after the development deltas, FB13 lies above all 50 resplits, and the NELL-995 row uses a split that does not match Table 1.
