"""Micro and macro query counts for link prediction test splits, and a random-resplit null.

Split files use the OpenKE layout: first line is the triple count, then one "head tail relation" line per triple.
A micro query is one per test triple and direction. A macro query is one per unique (?, r, t) or (h, r, ?) key over
the test triples; it is non-singleton when the key has more than one answer.
"""
import math
import random
from collections import Counter


def read_triples(path):
    with open(path, encoding="utf-8") as f:
        declared = int(f.readline().strip())
        triples = [tuple(int(x) for x in line.split()) for line in f if line.strip()]
    if len(triples) != declared:
        raise ValueError(f"{path}: header says {declared} triples, found {len(triples)}")
    return triples


def key_multiplicities(triples):
    """Answer count per macro key; head keys and tail keys are kept apart."""
    keys = Counter()
    for h, t, r in triples:
        keys[("head", r, t)] += 1
        keys[("tail", h, r)] += 1
    return keys


def counts(triples):
    keys = key_multiplicities(triples)
    macro = len(keys)
    non_singleton = sum(1 for m in keys.values() if m > 1)
    return {
        "micro": 2 * len(triples),
        "macro": macro,
        "non_singleton": non_singleton,
        "non_singleton_share": non_singleton / macro if macro else 0.0,
    }


def resplit_share(pool, n_test, seed):
    rng = random.Random(seed)
    return counts(rng.sample(pool, n_test))["non_singleton_share"]


def _hypergeom_p0_p1(d, pool_size, n_test):
    """P(X=0) and P(X=1) for X ~ Hypergeometric(pool_size, d successes, n_test draws), via log-gamma."""
    def log_comb(n, k):
        return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
    denom = log_comb(pool_size, n_test)
    p0 = math.exp(log_comb(pool_size - d, n_test) - denom) if pool_size - d >= n_test else 0.0
    p1 = math.exp(math.log(d) + log_comb(pool_size - d, n_test - 1) - denom) if pool_size - d >= n_test - 1 else 0.0
    return p0, p1


def expected_share(pool, n_test):
    """Ratio of expected non-singleton keys to expected macro keys under uniform sampling without replacement."""
    by_d = Counter(key_multiplicities(pool).values())
    n = len(pool)
    exp_macro = exp_ns = 0.0
    for d, n_keys in by_d.items():
        p0, p1 = _hypergeom_p0_p1(d, n, n_test)
        exp_macro += n_keys * (1.0 - p0)
        exp_ns += n_keys * (1.0 - p0 - p1)
    return exp_ns / exp_macro


def null_summary(shares):
    k = len(shares)
    mean = sum(shares) / k
    sd = math.sqrt(sum((s - mean) ** 2 for s in shares) / (k - 1)) if k > 1 else 0.0
    return {"seeds": k, "mean": mean, "sd": sd, "min": min(shares), "max": max(shares)}


def classify(official, null_mean, null_min, null_max, margin):
    """'equivalent' inside the margin, 'below' or 'above' when outside both the margin and the null range."""
    delta = official - null_mean
    if abs(delta) <= margin:
        return "equivalent"
    if delta < 0 and official < null_min:
        return "below"
    if delta > 0 and official > null_max:
        return "above"
    return "inconclusive"
