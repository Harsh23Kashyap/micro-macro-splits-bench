import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(PKG))
DATA = os.path.join(ROOT, "cache", "repos", "AugmentedKGE", "Datasets")
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(ROOT, "toolkit"))

DEV = ["FB15K237", "WN18RR"]
EVAL = ["FB13", "FB15K", "WN18", "BioKG", "Hetionet", "NELL-995", "YAGO3-10"]

# Table 1 of the paper: total triples, micro queries, macro queries, non-singleton percent (rounded).
TABLE1 = {
    "FB13": (345873, 47466, 23953, 7), "FB15K": (592213, 118142, 67016, 24),
    "FB15K237": (310116, 40932, 22850, 21), "WN18": (151442, 10000, 9028, 5),
    "WN18RR": (93003, 6268, 5716, 5), "BioKG": (2067998, 10340, 6719, 29),
    "Hetionet": (2250197, 11250, 8251, 14), "NELL-995": (139874, 4536, 3012, 9),
    "YAGO3-10": (1089040, 10000, 8560, 9),
}


def split_paths(name, data=DATA):
    return {s: os.path.join(data, name, f"{s}2id.txt") for s in ("train", "valid", "test")}
