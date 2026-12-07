# Environment setup

1. Install uv (0.11.31 used here) and Python 3.13 or later.
2. `cd environment && uv sync --frozen` installs pytest 8.3.4 from uv.lock.
3. Fetch the split files once into the shared cache:

```
cd <research-root>/cache/repos
git clone --filter=blob:none --sparse https://github.com/nari97/AugmentedKGE.git
cd AugmentedKGE && git checkout 3159d9030fdc3d82586980f43afff2344e41c963
git sparse-checkout set Datasets/FB15K237 Datasets/WN18RR Datasets/FB13 Datasets/FB15K Datasets/WN18 Datasets/BioKG Datasets/Hetionet Datasets/NELL-995 Datasets/YAGO3-10
```

4. Tests: from the package root, `environment/.venv/bin/python -m pytest -q tests`. The tests import the toolkit's integrity module through scripts/common.py, which expects the package two levels below the research root.
5. Scripts: `python3 scripts/baseline_table1.py` (development recount), `python3 scripts/dev_power.py` (development null), `python3 scripts/run_extension.py` (sealed; refuses to run without an intact seal or over existing results).

No credentials, network services or GPU are used.
