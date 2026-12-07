"""Sealed runner: official test-split non-singleton share against a uniform random-resplit null, evaluation cohort only."""
import argparse
import json
import os
import time

from common import EVAL, PKG, DATA, TABLE1, split_paths
import kgsplit
from prt import integrity

SEEDS = range(1000, 1050)
MARGIN = 0.01
MECHANISM_TOL = 0.003


def run_dataset(name, data):
    paths = split_paths(name, data)
    splits = {s: kgsplit.read_triples(p) for s, p in paths.items()}
    pool = splits["train"] + splits["valid"] + splits["test"]
    n = len(splits["test"])
    c = kgsplit.counts(splits["test"])
    null = kgsplit.null_summary([kgsplit.resplit_share(pool, n, s) for s in SEEDS])
    analytic = kgsplit.expected_share(pool, n)
    total, micro, macro, pct = TABLE1[name]
    return {
        "dataset": name, "n_test": n, "pool": len(pool),
        "table1_match": len(pool) == total and c["micro"] == micro and c["macro"] == macro
        and round(100 * c["non_singleton_share"]) == pct,
        "counts": c, "official": c["non_singleton_share"], "null": null, "analytic": analytic,
        "delta_pp": 100 * (c["non_singleton_share"] - null["mean"]),
        "mechanism_ok": abs(analytic - null["mean"]) <= MECHANISM_TOL,
        "class": kgsplit.classify(c["non_singleton_share"], null["mean"], null["min"], null["max"], MARGIN),
        "input_sha256": {s: integrity.sha256_file(p) for s, p in paths.items()},
    }


def main(pkg=PKG, data=DATA, datasets=EVAL):
    seal_path = os.path.join(pkg, "results", "freeze.json")
    if not os.path.exists(seal_path):
        raise SystemExit("no seal at results/freeze.json; refusing to run")
    changed = integrity.check_seal(pkg)
    if changed:
        raise SystemExit(f"seal broken: {changed}")
    out_dir = os.path.join(pkg, "results", "extension")
    if os.path.exists(os.path.join(out_dir, "primary.json")):
        raise SystemExit("results/extension/primary.json exists; refusing to overwrite")
    missing = [n for n in datasets for p in split_paths(n, data).values() if not os.path.exists(p)]
    if missing:
        raise SystemExit(f"split files missing for {sorted(set(missing))}")
    progress = os.path.join(out_dir, "progress.jsonl")
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for name in datasets:
        started = time.time()
        row = run_dataset(name, data)
        row["seconds"] = round(time.time() - started, 2)
        rows.append(row)
        integrity.append_progress(progress, {"dataset": name, "class": row["class"], "seconds": row["seconds"]})
    summary = {
        "equivalent": sum(r["class"] == "equivalent" for r in rows), "datasets": len(rows),
        "below": sum(r["class"] == "below" for r in rows), "above": sum(r["class"] == "above" for r in rows),
        "inconclusive": sum(r["class"] == "inconclusive" for r in rows),
        "mechanism_ok": sum(r["mechanism_ok"] for r in rows), "table1_match": sum(r["table1_match"] for r in rows),
    }
    with integrity.open_new(os.path.join(out_dir, "primary.json")) as f:
        json.dump({"margin": MARGIN, "seeds": list(SEEDS), "summary": summary, "rows": rows}, f, indent=1)
    with integrity.open_new(os.path.join(pkg, "results", "extension-run.json")) as f:
        json.dump({"ran": True, "exit_code": 0, "outputs": ["results/extension/primary.json",
                                                             "results/extension/progress.jsonl"]}, f, indent=1)
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=DATA)
    args = ap.parse_args()
    print(json.dumps(main(data=args.data), indent=1))
