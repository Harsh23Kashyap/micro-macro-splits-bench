# src

`kgsplit.py`: reads OpenKE-layout split files, counts micro and macro queries and the non-singleton share, draws uniform random resplits and gives the closed-form hypergeometric expectation. Standard library only. Sealed in results/freeze.json; do not edit it (a change needs AMENDMENT-1.md).

Tests: `environment/.venv/bin/python -m pytest -q tests` from the package folder.
