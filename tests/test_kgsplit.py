import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import kgsplit  # noqa: E402

TOY = [(0, 1, 0), (0, 2, 0), (3, 1, 0), (4, 5, 1)]


def test_counts_toy():
    c = kgsplit.counts(TOY)
    # head keys (r, t): (0,1) twice, (0,2), (1,5); tail keys (h, r): (0,0) twice, (3,0), (4,1)
    assert c["micro"] == 8
    assert c["macro"] == 6
    assert c["non_singleton"] == 2


def test_read_triples_checks_header(tmp_path):
    p = tmp_path / "t.txt"
    p.write_text("2\n0 1 0\n")
    try:
        kgsplit.read_triples(str(p))
    except ValueError:
        return
    raise AssertionError("header mismatch not caught")


def test_expected_share_matches_enumeration():
    pool = TOY + [(0, 6, 0), (7, 6, 0)]
    n = 3
    ns = macro = 0
    for sub in itertools.combinations(pool, n):
        c = kgsplit.counts(list(sub))
        ns += c["non_singleton"]
        macro += c["macro"]
    assert abs(kgsplit.expected_share(pool, n) - ns / macro) < 1e-12


def test_resplit_is_seeded():
    pool = [(i, i + 1, i % 3) for i in range(200)]
    assert kgsplit.resplit_share(pool, 50, 7) == kgsplit.resplit_share(pool, 50, 7)


def test_classify():
    assert kgsplit.classify(0.205, 0.20, 0.198, 0.202, 0.01) == "equivalent"
    assert kgsplit.classify(0.18, 0.20, 0.198, 0.202, 0.01) == "below"
    assert kgsplit.classify(0.22, 0.20, 0.198, 0.202, 0.01) == "above"
    assert kgsplit.classify(0.22, 0.20, 0.15, 0.25, 0.01) == "inconclusive"
