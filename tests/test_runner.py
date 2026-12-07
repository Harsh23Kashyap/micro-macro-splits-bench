import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "scripts"))
import run_extension  # noqa: E402
from prt import integrity  # noqa: E402


def _write_split(d, name, triples):
    os.makedirs(os.path.join(d, name), exist_ok=True)
    for s, rows in triples.items():
        with open(os.path.join(d, name, f"{s}2id.txt"), "w") as f:
            f.write(f"{len(rows)}\n" + "".join(f"{h} {t} {r}\n" for h, t, r in rows))


@pytest.fixture
def fake(tmp_path):
    pkg = tmp_path / "pkg"
    (pkg / "results").mkdir(parents=True)
    (pkg / "PROTOCOL.md").write_text("x")
    data = tmp_path / "data"
    rows = [(i, (i * 7) % 40, i % 4) for i in range(120)]
    _write_split(str(data), "FB13", {"train": rows[:80], "valid": rows[80:100], "test": rows[100:]})
    return str(pkg), str(data)


def test_refuses_without_seal(fake):
    pkg, data = fake
    with pytest.raises(SystemExit, match="no seal"):
        run_extension.main(pkg, data, ["FB13"])


def test_refuses_on_changed_seal(fake):
    pkg, data = fake
    integrity.seal(pkg, ["PROTOCOL.md"])
    with open(os.path.join(pkg, "PROTOCOL.md"), "w") as f:
        f.write("edited")
    with pytest.raises(SystemExit, match="seal broken"):
        run_extension.main(pkg, data, ["FB13"])


def test_runs_once_then_refuses_overwrite(fake):
    pkg, data = fake
    integrity.seal(pkg, ["PROTOCOL.md"])
    summary = run_extension.main(pkg, data, ["FB13"])
    assert summary["datasets"] == 1
    with open(os.path.join(pkg, "results", "extension-run.json")) as f:
        assert json.load(f)["ran"] is True
    with pytest.raises(SystemExit, match="refusing to overwrite"):
        run_extension.main(pkg, data, ["FB13"])


def test_refuses_missing_data(fake):
    pkg, data = fake
    integrity.seal(pkg, ["PROTOCOL.md"])
    with pytest.raises(SystemExit, match="split files missing"):
        run_extension.main(pkg, data, ["FB15K"])
