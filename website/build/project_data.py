"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


PRIMARY = "results/extension/primary.json"
ROW_CLAIMS = ["T1", "T2", "T3", "T4", "T5", "T6", "T7"]


def project_splits(claims):
    """One entry per evaluation benchmark: plotting values from the sealed run, display strings from its claim."""
    primary = json.load(open(os.path.join(PKG, PRIMARY)))
    by_id = {c["id"]: c for c in claims}
    out = []
    for i, row in enumerate(primary["rows"]):
        claim = by_id[ROW_CLAIMS[i]]
        assert claim["text"].startswith(row["dataset"] + ":"), f"{claim['id']} does not describe {row['dataset']}"
        out.append({
            "name": row["dataset"],
            "claim_id": claim["id"],
            "official": row["official"],
            "null_mean": row["null"]["mean"],
            "null_min": row["null"]["min"],
            "null_max": row["null"]["max"],
            "delta_pp": row["delta_pp"],
            "class": row["class"],
            "table1_match": row["table1_match"],
            "shown": dict(zip(["official", "non_singleton", "macro", "null_mean", "null_min", "null_max", "delta"], claim["display_values"])),
        })
    return out


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    data["source_sha256"] = sha256(os.path.join(PKG, PRIMARY))
    data["splits"] = project_splits(claims)
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
