# Feasibility

Checked 2026-12-02 on the laptop (Apple Silicon, Darwin 25.6.0), CPU only.

## Tools

- Analysis code: Python standard library only (src/kgsplit.py). Runs under the system Python 3.14.6 and the locked environment's CPython 3.13.14.
- Tests: pytest 8.3.4 and pluggy 1.7.0 through uv 0.11.31. Lockfile environment/uv.lock (sha256 357409a1941999ad0e55c851507cb01d7fbc3aebbdcbdbe97c2e854c43908937), project file environment/pyproject.toml.
- Install commands used: `cd environment && uv lock && uv sync`, then `environment/.venv/bin/python -m pytest -q tests` (9 passed, 0.06 s).

## Inputs

AugmentedKGE Datasets folder, commit 3159d9030fdc3d82586980f43afff2344e41c963, sparse checkout in the shared cache (cache/repos/AugmentedKGE). Development slice sha256:

| File | sha256 |
|---|---|
| FB15K237/train2id.txt | 5f44223a02b39b8e398e77a787feb4f06e9ffccf1ae87047bbf38fcc8cc08bd2 |
| FB15K237/valid2id.txt | 7d21e778de4369d5348f5cff23a08dc847ab5fce4b5f07c80113297d2dc60a86 |
| FB15K237/test2id.txt | 6027e649c1716ac9c1ef2f24672a416aa277aff3e14850ef915ac5a21df70417 |
| WN18RR/train2id.txt | 5bc06b8ff99cc6792a4fb455371de3b2ea7d5564d4da8e8ea34cdc81d70fd013 |
| WN18RR/valid2id.txt | 5cf2dc67befb085ff06677440845bac6f12b20238d2bd49eb5b158c30d718725 |
| WN18RR/test2id.txt | 3a0017f54a2c375922e44433e4ffe65a88b633efaf7aa6cf570c02648c60c38d |

The seven evaluation folders are not downloaded. Their train, valid and test files total 90,743,724 bytes in the repository tree, and the whole seven folders 229,482,415 bytes (BioKG train2id.txt 27,985,420 bytes and Hetionet train2id.txt 30,249,595 bytes are the largest split files), inside the cache cap. The runner hashes every input it reads into its output.

## Preflight

- Baseline recount (actual local execution): 0.26 s for both development datasets, exact Table 1 match. See BASELINE_FIDELITY.md.
- Discriminating-power check (actual local execution): 20 resplits per development dataset in 0.73 s total; null standard deviation 0.24 points (FB15K-237) and 0.25 points (WN18RR). The paper's ordering holds in both the official splits (21.42% above 5.18%) and the null means (20.61% above 5.02%), and a 1 point margin is about four null standard deviations, so the design resolves the endpoint at 7 datasets and 50 seeds.
- Expected evaluation cost: 50 resplits on seven datasets, the largest pool 2,250,197 triples; estimated under 5 minutes of CPU and under 1 GB of memory, not yet measured.
