# validate

`validate_extension.py`: a separately written check of results/extension/primary.json. It recomputes every count, share, null statistic and classification from the raw split files and the paper's query definitions, imports no package module, and plants 8 corruptions to confirm each is rejected.

Run from the package folder: `python3 -B validate/validate_extension.py --out "$(mktemp -d)/validation.json"`. The saved record is results/extension-validation.json (88 of 88 checks passed).
