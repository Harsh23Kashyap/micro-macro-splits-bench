# Gap

## Demonstrated

Klecan and Rivero (CIKM 2026) show that link prediction test splits contain macro queries with more than one correct answer. On nine benchmarks, 5% to 29% of macro queries are non-singleton (Table 1), and moving from micro to macro averaging changes RR, Hits@k, Bpref, RBP and AP scores for ten pre-trained models (Figures 7 to 10). Assumptions: the standard published splits, the filtered setting, top-1000 ranked entities per micro query, and models trained to optimize micro RR on validation.

## Reproducible here

Table 1 depends only on the split files. On the development slice the recount matches exactly: FB15K-237 40,932 micro, 22,850 macro, 4,895 non-singleton (21.42%, reported 21%); WN18RR 6,268 micro, 5,716 macro, 296 non-singleton (5.18%, reported 5%). Figures 7 to 10 need the authors' rank files on Google Drive, which were not checked and are unrun here.

## Weakness

The paper's limitations section states that published splits do not preserve answer-multiplicity distributions, so models cannot simply be reused on reshuffled splits. The paper does not say what sets the non-singleton share of a given split: the graph itself (how many answers each (h, r, ?) and (?, r, t) key has over all triples) and the test fraction, or the way each benchmark's builders drew and filtered the test set. If the share is fixed by the graph and the test fraction, a resplit of the same size keeps it; if not, resplitting changes the macro evaluation itself.

## Prior work

Within the paper: Table 1 and Figures 5 and 6 describe the share and answer counts per split but compare no split against a random alternative. The paper cites FB15K-237 to Toutanova and Chen (2015), reference 43, and uses each split as published; it does not relate how any split was drawn or filtered to its multiplicity. No literature search was run at quick depth.

## Outcomes

- Useful: per dataset, the official share falls within 1 percentage point of a uniform random resplit of the same test size, so the share is a property of the graph and the test fraction, and reshuffled splits keep comparable multiplicity. Equally useful: shares that differ by more than 1 point name the benchmarks whose split construction shapes the macro evaluation.
- Tie: deltas inside 1 point but outside the null range (FB15K-237 on the development slice: 0.82 points, null maximum 0.32 points above the null mean) mean a small but real construction effect.
- Failure: the analytic sampling expectation disagrees with the Monte Carlo null by more than 0.3 points, which means the null is not explained by multiplicity sampling, or Table 1 counts do not reproduce on the evaluation datasets.
