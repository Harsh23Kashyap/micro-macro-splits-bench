# scripts

- `common.py`: package, cache and toolkit paths, the dataset list and the paper's Table 1 values.
- `baseline_table1.py`: development recount of Table 1 (FB15K-237 and WN18RR).
- `dev_power.py`: development resplit null (20 seeds) used to check the margin.
- `run_extension.py`: the sealed runner for the seven evaluation datasets. It refuses to run without an intact seal or over existing results.

Run from the package folder, for example `environment/.venv/bin/python -B scripts/baseline_table1.py`. The split files must be in `cache/repos/AugmentedKGE` two levels above the package (environment/README.md).
