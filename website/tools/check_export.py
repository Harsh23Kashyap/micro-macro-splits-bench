"""Check a downloaded split card against the site's data.json. Usage: python3 tools/check_export.py <card.json> [data.json]"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DATA = [os.path.join(HERE, "..", "dist", "data.json"), os.path.join(HERE, "..", "public", "data.json")]
MARGIN_PP = 1.0
FIELDS = ("official", "null_mean", "null_min", "null_max", "delta_pp", "class", "table1_match", "claim_id", "shown")


def main(argv):
    card = json.load(open(argv[1]))
    data_path = argv[2] if len(argv) > 2 else next(p for p in DEFAULT_DATA if os.path.exists(p))
    data = json.load(open(data_path))
    problems = []
    if card.get("schema") != 1 or card.get("kind") != "split-card":
        problems.append("not a split card")
    if card.get("data_sha256") != data["data_sha256"]:
        problems.append("data_sha256 differs from the site data")
    if card.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    claim_ids = {c["id"] for c in data["claims"]}
    for cid in card.get("claim_ids", []):
        if cid not in claim_ids:
            problems.append(f"unknown claim id {cid}")
    splits = {s["name"]: s for s in data["splits"]}
    cards = card.get("cards", [])
    if not cards:
        problems.append("no split in the card")
    for entry in cards:
        src = splits.get(entry.get("name"))
        if src is None:
            problems.append(f"unknown split {entry.get('name')}")
            continue
        for key in FIELDS:
            if entry.get(key) != src[key]:
                problems.append(f"{src['name']}: {key} differs from the site data")
        if src["claim_id"] not in card.get("claim_ids", []):
            problems.append(f"{src['name']}: claim {src['claim_id']} not cited")
        delta = (entry["official"] - entry["null_mean"]) * 100
        if abs(delta - entry["delta_pp"]) > 1e-9:
            problems.append(f"{src['name']}: delta_pp does not follow from official and null_mean")
        expected = "equivalent" if abs(delta) <= MARGIN_PP else ("above" if delta > 0 else "below")
        if expected != entry["class"]:
            problems.append(f"{src['name']}: class {entry['class']} does not follow from the 1 point margin")
    for p in problems:
        print("FAIL", p)
    print("split card", "FAIL" if problems else "PASS", f"({len(cards)} split{'s' if len(cards) != 1 else ''})")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
