"""Recompute Table 1 counts for the development datasets and compare with the reported values."""
import json
import sys

from common import DEV, TABLE1, split_paths
import kgsplit
from prt import integrity


def table1_row(name):
    paths = split_paths(name)
    splits = {s: kgsplit.read_triples(p) for s, p in paths.items()}
    c = kgsplit.counts(splits["test"])
    total, micro, macro, pct = TABLE1[name]
    ours_total = sum(len(v) for v in splits.values())
    return {
        "dataset": name,
        "reported": {"triples": total, "micro": micro, "macro": macro, "non_singleton_pct": pct},
        "ours": {"triples": ours_total, **c, "non_singleton_pct": round(100 * c["non_singleton_share"], 2)},
        "within_tolerance": ours_total == total and c["micro"] == micro and c["macro"] == macro
        and round(100 * c["non_singleton_share"]) == pct,
        "input_sha256": {s: integrity.sha256_file(p) for s, p in paths.items()},
    }


if __name__ == "__main__":
    names = sys.argv[1:] or DEV
    print(json.dumps([table1_row(n) for n in names], indent=1))
