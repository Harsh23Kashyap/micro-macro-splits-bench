# Micro and macro query splits: a random-resplit check

An independent study of "Micro vs. Macro Averaging for Link Prediction Evaluation in Knowledge Graphs" (Lydia Klecan and Carlos R. Rivero, CIKM 2026, https://doi.org/10.1145/3799682.3840137, CC BY 4.0); not affiliated with or endorsed by its authors. Built by Harsh Kashyap.

- [Live study and interactive explorer](https://harsh23kashyap.github.io/micro-macro-splits-bench/)
- [GitHub repository](https://github.com/Harsh23Kashyap/micro-macro-splits-bench)

## Question

The paper's Table 1 reports, for nine link prediction benchmarks, how many macro queries in the test split have more than one correct answer (the non-singleton share, 5% to 29%). This study asks whether each official test split's share is what a uniform random split of the same size would give.

## Finding

- On 6 of 7 evaluation datasets the official share is within 1 percentage point of the mean of 50 uniform random resplits. The registered target (at least 6 of 7) is met.
- Control beside it: all train, valid and test triples pooled, then the official test size drawn with seeds 1000 to 1049.
- The exception is BioKG: 29.25% official (1,965 of 6,719 macro queries) against a resplit mean of 27.78% (range 26.83% to 28.94%), 1.47 points above. The second hypothesis (at least 2 of 7 outside the margin) is not supported.
- FB13 passes the rule at 0.39 points but lies above all 50 resplits.
- Main limit: no model was trained or scored, so this says nothing about whether model scores change under resplitting.

Full table: FINDINGS.md. Every claim with its evidence pointer: CLAIMS.md and claims.json.

## What was reproduced, extended and built

- Reproduced: the Table 1 counts (triples, micro and macro queries, non-singleton share) from the public split files. They match exactly on 8 of 9 datasets. NELL-995 does not match the published test2id.txt (154,213 triples, 7,984 micro, 4,994 macro against the paper's 139,874, 4,536, 3,012); the folder's new_ and resplit_ files were not checked.
- Extended and measured: the random-resplit null above, plus a closed-form hypergeometric expectation that agrees with the resplit mean within 0.3 points on 7 of 7 datasets.
- Built: a static site with a split bench (pick a dataset, read its evidence sheet, compare two splits, export a split card with its own checker).

## Run it

Requirements: Python 3.13 or later, uv, Node 20 or later. No GPU, network service or credentials.

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -m pytest -q tests
```

The split files come from https://github.com/nari97/AugmentedKGE at commit 3159d9030fdc3d82586980f43afff2344e41c963 (sparse checkout command in environment/README.md). They are read from `cache/repos/AugmentedKGE` two levels above this folder and are not redistributed here.

- Validator: `python3 -B validate/validate_extension.py --out "$(mktemp -d)/validation.json"`
- Clean rerun: `python3 -B rerun/rerun_extension.py` (checks the seal first, writes results/rerun/primary.json)
- Site: `cd website && npm ci && npm run build && npm run check && npm run preview`

## Evidence labels

- Extension and Table 1 recount: actual local execution, sealed protocol (results/freeze.json).
- Validator: separately implemented local validation, 88 of 88 checks passed, 8 of 8 planted corruptions rejected.
- Rerun: clean rerun, 0 differences.
- Site: locally QA checked, 39 of 39 checks passed. Hosted site: awaiting deployment.

## Limits

- Seven datasets is a small count.
- The 1 point margin was fixed after seeing the development deltas (0.82 and 0.16 points); it is wide next to the resplit standard deviation (0.10 to 0.49 points).
- Why BioKG's split holds more multi-answer queries than chance is not known.
- The paper was read at quick depth: 6 of 8 pages read, 2 skimmed.

## Licenses and credits

Our code: MIT (LICENSE). The paper is CC BY 4.0. The authors' code repository and the split-file repository carry no license, so no code or data from them is included; the counting is reimplemented. Details: DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
