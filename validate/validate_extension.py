"""Separate validator for results/extension/primary.json.

Written from PROTOCOL.md, the raw split files and the paper's query definitions only; it imports no
package module. Recomputes every count, the null, the closed-form expectation, each classification
and the primary endpoint, then checks that planted corruptions of the record are rejected.
Usage: python3 -B validate/validate_extension.py [--out results/extension-validation.json]
"""
import argparse
import copy
import hashlib
import json
import math
import os
import random
import statistics
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.dirname(PKG)), "cache", "repos", "AugmentedKGE", "Datasets")
RECORD = "results/extension/primary.json"
PROGRESS = "results/extension/progress.jsonl"

# PROTOCOL.md: evaluation cohort in fixed order, seeds 1000 to 1049, margin 1 point, mechanism tolerance 0.3 points.
COHORT = ["FB13", "FB15K", "WN18", "BioKG", "Hetionet", "NELL-995", "YAGO3-10"]
SEEDS = list(range(1000, 1050))
MARGIN = 0.01
MECH_TOL = 0.003
# Paper Table 1: triples, micro queries, macro queries, non-singleton percent (whole percent).
TABLE1 = {
    "FB13": (345873, 47466, 23953, 7), "FB15K": (592213, 118142, 67016, 24), "WN18": (151442, 10000, 9028, 5),
    "BioKG": (2067998, 10340, 6719, 29), "Hetionet": (2250197, 11250, 8251, 14),
    "NELL-995": (139874, 4536, 3012, 9), "YAGO3-10": (1089040, 10000, 8560, 9),
}
EXACT = 1e-12


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_split(path):
    """OpenKE layout: first line is the triple count, then 'head tail relation' per line."""
    with open(path) as f:
        declared = int(f.readline().strip())
        rows = [tuple(int(x) for x in line.split()) for line in f if line.strip()]
    return declared, rows


def query_stats(test):
    """Two micro queries per test triple; macro query keys (h, r, ?) and (?, r, t) with their answer sets."""
    answers = {}
    for h, t, r in test:
        answers.setdefault(("tail", h, r), set()).add(t)
        answers.setdefault(("head", t, r), set()).add(h)
    macro = len(answers)
    ns = sum(1 for a in answers.values() if len(a) > 1)
    return {"micro": 2 * len(test), "macro": macro, "non_singleton": ns, "share": ns / macro}


def closed_form(pool, n):
    """Expected non-singleton keys over expected keys for a size-n sample without replacement."""
    mult = {}
    for h, t, r in pool:
        for k in (("tail", h, r), ("head", t, r)):
            mult[k] = mult.get(k, 0) + 1
    big_n = len(pool)
    lc = lambda a, b: math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)
    base = lc(big_n, n)
    e_keys = e_ns = 0.0
    by_d = {}
    for d in mult.values():
        by_d[d] = by_d.get(d, 0) + 1
    for d, cnt in by_d.items():
        p0 = math.exp(lc(big_n - d, n) - base) if big_n - d >= n else 0.0
        p1 = d * math.exp(lc(big_n - d, n - 1) - base) if big_n - d >= n - 1 else 0.0
        e_keys += cnt * (1 - p0)
        e_ns += cnt * (1 - p0 - p1)
    return e_ns / e_keys


def label(official, mean, lo, hi):
    if abs(official - mean) <= MARGIN:
        return "equivalent"
    if official < mean and official < lo:
        return "below"
    if official > mean and official > hi:
        return "above"
    return "inconclusive"


def recompute(data=DATA):
    out = {}
    for name in COHORT:
        files = {s: os.path.join(data, name, f"{s}2id.txt") for s in ("train", "valid", "test")}
        splits, declared = {}, {}
        for s, p in files.items():
            declared[s], splits[s] = load_split(p)
        pool = splits["train"] + splits["valid"] + splits["test"]
        n = len(splits["test"])
        q = query_stats(splits["test"])
        shares = [query_stats(random.Random(seed).sample(pool, n))["share"] for seed in SEEDS]
        mean = statistics.fmean(shares)
        analytic = closed_form(pool, n)
        total, micro, macro, pct = TABLE1[name]
        out[name] = {
            "sha256": {s: sha256(p) for s, p in files.items()},
            "declared_ok": all(declared[s] == len(splits[s]) for s in files),
            "n_test": n, "pool": len(pool), "q": q,
            "null": {"mean": mean, "sd_sample": statistics.stdev(shares), "sd_pop": statistics.pstdev(shares),
                     "min": min(shares), "max": max(shares), "seeds": len(shares)},
            "analytic": analytic, "mechanism_ok": abs(analytic - mean) <= MECH_TOL,
            "table1_match": len(pool) == total and q["micro"] == micro and q["macro"] == macro
            and round(100 * q["share"]) == pct,
            "class": label(q["share"], mean, min(shares), max(shares)),
            "test_overlap_train": len(set(splits["test"]) & set(splits["train"])),
        }
    return out


def close(a, b, tol=EXACT):
    return isinstance(a, (int, float)) and abs(a - b) <= tol


def check(rec, re, progress):
    checks = []
    add = lambda name, ok, detail="": checks.append({"name": name, "ok": bool(ok), "detail": detail})
    rows = rec.get("rows", [])
    add("margin and seeds as registered", rec.get("margin") == MARGIN and rec.get("seeds") == SEEDS)
    add("cohort membership and order", [r.get("dataset") for r in rows] == COHORT,
        str([r.get("dataset") for r in rows]))
    by = {r.get("dataset"): r for r in rows}
    for name in COHORT:
        r, v = by.get(name, {}), re[name]
        c, nl = r.get("counts", {}), r.get("null", {})
        add(f"{name}: input hashes", r.get("input_sha256") == v["sha256"])
        add(f"{name}: split header counts", v["declared_ok"])
        add(f"{name}: n_test and pool", r.get("n_test") == v["n_test"] and r.get("pool") == v["pool"],
            f"n_test {v['n_test']}, pool {v['pool']}")
        add(f"{name}: micro, macro, non-singleton", c.get("micro") == v["q"]["micro"]
            and c.get("macro") == v["q"]["macro"] and c.get("non_singleton") == v["q"]["non_singleton"],
            f"{v['q']['micro']} micro, {v['q']['macro']} macro, {v['q']['non_singleton']} non-singleton")
        add(f"{name}: identities", c.get("micro") == 2 * r.get("n_test", -1)
            and 0 <= c.get("non_singleton", -1) <= c.get("macro", -1) <= c.get("micro", -1)
            and close(c.get("non_singleton_share"), c.get("non_singleton", 0) / max(c.get("macro", 1), 1))
            and close(r.get("official"), c.get("non_singleton_share", -1)))
        add(f"{name}: official share", close(r.get("official"), v["q"]["share"]), f"{v['q']['share']:.6f}")
        sd_ok = close(nl.get("sd"), v["null"]["sd_sample"]) or close(nl.get("sd"), v["null"]["sd_pop"])
        add(f"{name}: null mean, sd, range, seeds", close(nl.get("mean"), v["null"]["mean"]) and sd_ok
            and close(nl.get("min"), v["null"]["min"]) and close(nl.get("max"), v["null"]["max"])
            and nl.get("seeds") == v["null"]["seeds"], f"mean {v['null']['mean']:.6f}")
        add(f"{name}: closed form", close(r.get("analytic"), v["analytic"], 1e-9), f"{v['analytic']:.6f}")
        add(f"{name}: delta_pp", close(r.get("delta_pp"), 100 * (v["q"]["share"] - v["null"]["mean"]), 1e-9))
        add(f"{name}: mechanism flag", r.get("mechanism_ok") == v["mechanism_ok"])
        add(f"{name}: Table 1 flag", r.get("table1_match") == v["table1_match"])
        add(f"{name}: classification", r.get("class") == v["class"], v["class"])
    labels = [re[n]["class"] for n in COHORT]
    want = {"equivalent": labels.count("equivalent"), "datasets": len(COHORT), "below": labels.count("below"),
            "above": labels.count("above"), "inconclusive": labels.count("inconclusive"),
            "mechanism_ok": sum(re[n]["mechanism_ok"] for n in COHORT),
            "table1_match": sum(re[n]["table1_match"] for n in COHORT)}
    add("summary counts", rec.get("summary") == want, json.dumps(want))
    add("progress log", [(p.get("dataset"), p.get("class")) for p in progress] == list(zip(COHORT, labels)))
    return checks, want


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/extension-validation.json")
    args = ap.parse_args()
    rec_path = os.path.join(PKG, RECORD)
    with open(rec_path) as f:
        rec = json.load(f)
    with open(os.path.join(PKG, PROGRESS)) as f:
        progress = [json.loads(line) for line in f if line.strip()]
    re = recompute()
    checks, want = check(rec, re, progress)

    def corrupt(fn):
        bad = copy.deepcopy(rec)
        fn(bad)
        return not all(c["ok"] for c in check(bad, re, progress)[0])

    def membership(r):
        r["rows"][5] = copy.deepcopy(r["rows"][5]) | {"dataset": "FB15K237"}

    def flip(r):
        row = r["rows"][3]
        row["class"] = "equivalent" if row["class"] != "equivalent" else "above"
        r["summary"]["equivalent"] += 1 if row["class"] == "equivalent" else -1
        r["summary"]["above"] -= 1 if row["class"] == "equivalent" else 0

    tests = [
        ("reorder rows (swap first two datasets)", lambda r: r["rows"].__setitem__(slice(0, 2), r["rows"][1::-1])),
        ("score change (official share of WN18 plus 0.001)",
         lambda r: r["rows"][2].update(official=r["rows"][2]["official"] + 0.001)),
        ("null mean change (FB13 minus 0.0005)", lambda r: r["rows"][0]["null"].update(mean=r["rows"][0]["null"]["mean"] - 0.0005)),
        ("count change (FB15K macro plus 1)", lambda r: r["rows"][1]["counts"].update(macro=r["rows"][1]["counts"]["macro"] + 1)),
        ("membership change (NELL-995 relabelled FB15K237)", membership),
        ("membership change (drop YAGO3-10)", lambda r: r["rows"].pop()),
        ("label flip (BioKG class, summary adjusted to match)", flip),
        ("hash change (FB13 test sha256)", lambda r: r["rows"][0]["input_sha256"].update(test="0" * 64)),
    ]
    corruption = [{"name": n, "rejected": corrupt(fn)} for n, fn in tests]
    passed = all(c["ok"] for c in checks) and all(t["rejected"] for t in corruption)
    out = {
        "validator": "validate/validate_extension.py",
        "label": "separately implemented local validation",
        "inputs": {RECORD: sha256(rec_path), PROGRESS: sha256(os.path.join(PKG, PROGRESS))},
        "passed": passed, "checks": checks, "corruption_tests": corruption,
        "recomputed": {"primary_endpoint": want["equivalent"], "summary": want,
                       "per_dataset": {n: {"class": re[n]["class"], "official": re[n]["q"]["share"],
                                           "null_mean": re[n]["null"]["mean"], "table1_match": re[n]["table1_match"],
                                           "test_triples_also_in_train": re[n]["test_overlap_train"]}
                                       for n in COHORT}},
        "notes": "macro keys use answer sets; null sd accepted as sample or population sd; test_triples_also_in_train is reported, not judged",
    }
    out_path = os.path.join(PKG, args.out)
    with open(out_path, "x") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"passed": passed, "failed_checks": [c["name"] for c in checks if not c["ok"]],
                      "corruption": corruption, "primary_endpoint": want["equivalent"]}, indent=1))
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
