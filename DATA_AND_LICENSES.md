# Data and licenses

| Item | Source | License | In this package |
|---|---|---|---|
| Paper | https://doi.org/10.1145/3799682.3840137 | CC BY 4.0 | Cited only; the PDF is not redistributed |
| Benchmark splits (FB13, FB15K, FB15K-237, WN18, WN18RR, BioKG, Hetionet, NELL-995, YAGO3-10) | https://github.com/nari97/AugmentedKGE at commit 3159d9030fdc3d82586980f43afff2344e41c963 | No LICENSE file in the repository | Not included; fetched into a shared cache outside the package (environment/README.md). Results hold counts, shares and sha256 hashes of the files only |
| Authors' code | https://github.com/crrivero/cikm26 at commit b0cae5fb679cf7627d269abe5ba140d29aeed649 | No LICENSE file | Not included; read only, the counting is reimplemented in src/kgsplit.py |
| Model rank files (Figures 7 to 10) | Google Drive folder named in the authors' README | Not checked | Not used |
| Our code, results and site | This package | MIT (LICENSE) | Included |
| pytest 8.3.4 | PyPI | MIT | Installed from environment/uv.lock, not redistributed |
| Vite, TypeScript | npm | MIT, Apache 2.0 | Build-time only (website/package-lock.json) |
