# Ideas

## Candidates

1. Random-resplit null for the non-singleton share. Compare each benchmark's official test-split share with uniform random resplits of the pooled triples at the same test size, plus a closed-form hypergeometric expectation from the full-graph key multiplicities. Data only, seconds per dataset.
2. Micro to macro score shift against non-singleton share. Regress the per-dataset micro to macro RR change (Figure 7) on the non-singleton share from Table 1. Needs the authors' rank files, which are unchecked, so it cannot be scheduled at quick depth.
3. Isolate averaging from the change of evaluation unit. Score macro queries with micro averaging over the unique queries only (one rank per unique key, ignoring other answers) to separate the deduplication effect from the multi-answer rank adaptation. Also needs rank files.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the source paper itself, Klecan and Rivero, Micro vs. Macro Averaging for Link Prediction Evaluation in Knowledge Graphs (CIKM 2026, https://doi.org/10.1145/3799682.3840137), whose limitations section raises split multiplicity without testing it. Toutanova and Chen (2015), cited there as the source of FB15K-237, was not read here.

## Chosen hypothesis

Candidate 1. Mechanism: when a test set is drawn uniformly from all triples, a macro key with d answers in the full graph lands in the test set with k answers following a hypergeometric law, so the expected non-singleton share is set by the multiplicity distribution of the graph and the test fraction alone.

- H1: for each evaluation dataset the official share is within 1 percentage point of the random-resplit null mean.
- H2: for some datasets the official share lies more than 1 point from the null mean and outside the null range, meaning the benchmark's construction raised or lowered multiplicity.

The two are told apart per dataset by the sealed classifier (equivalent, below, above, inconclusive), and the mechanism is checked by requiring the analytic expectation to agree with the Monte Carlo null mean within 0.3 points.
