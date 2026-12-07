# Baseline fidelity

Reported, Ours and Tolerance written on 2026-12-02 before the baseline script ran.

## Reported

Table 1 of Klecan and Rivero (CIKM 2026, page 3): per dataset, total triples, micro query count, macro query count and the non-singleton share of macro queries rounded to a whole percent. The development slice is two of nine rows:

- FB15K-237: 310,116 triples, 40,932 micro, 22,850 macro, 21% non-singleton.
- WN18RR: 93,003 triples, 6,268 micro, 5,716 macro, 5% non-singleton.

The authors release no Table 1 output file. Their rank files (Google Drive) serve Figures 7 to 10, not Table 1, so this baseline is a recount from the public split files, not a released-output replay.

## Ours

- Input: train2id.txt, valid2id.txt and test2id.txt from the AugmentedKGE Datasets folder at commit 3159d9030fdc3d82586980f43afff2344e41c963. The paper's code reads `<split>2id.txt` through DataLoader.py; the README names this repository as the data source.
- Counting is reimplemented in src/kgsplit.py (the paper's code has no license, so nothing is copied). Micro: two queries per test triple. Macro: one query per unique (?, r, t) or (h, r, ?) key in the test file. Non-singleton: a key with more than one answer.
- No models, no ranking, no filtering step: Table 1 depends only on the split files.

## Tolerance

Exact match on triples, micro and macro counts, and our non-singleton share rounded to a whole percent equals the reported percent. Any other result is a discrepancy.

## Verdict

Run 2026-12-02 as `python3 scripts/baseline_table1.py`, receipt results/baseline/receipt-table1.json.gz, output results/baseline/table1-dev.json. Label: actual local execution.

| Dataset | Triples (ours / reported) | Micro | Macro | Non-singleton |
|---|---|---|---|---|
| FB15K-237 | 310,116 / 310,116 | 40,932 / 40,932 | 22,850 / 22,850 | 21.42% (4,895 of 22,850) / 21% |
| WN18RR | 93,003 / 93,003 | 6,268 / 6,268 | 5,716 / 5,716 | 5.18% (296 of 5,716) / 5% |

Within tolerance on both development datasets (2 of 2). The seven other rows are unrun here; the sealed runner recounts them as a secondary measure.
