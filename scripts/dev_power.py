"""Discriminating-power check on the development datasets: null spread from random resplits against the margin."""
import json
import sys

from common import DEV, split_paths
import kgsplit

SEEDS = range(20)

if __name__ == "__main__":
    out = []
    for name in sys.argv[1:] or DEV:
        splits = {s: kgsplit.read_triples(p) for s, p in split_paths(name).items()}
        pool = splits["train"] + splits["valid"] + splits["test"]
        n = len(splits["test"])
        official = kgsplit.counts(splits["test"])["non_singleton_share"]
        null = kgsplit.null_summary([kgsplit.resplit_share(pool, n, s) for s in SEEDS])
        out.append({"dataset": name, "n_test": n, "pool": len(pool), "official": official,
                    "null": null, "analytic": kgsplit.expected_share(pool, n),
                    "delta_pp": 100 * (official - null["mean"])})
    print(json.dumps(out, indent=1))
