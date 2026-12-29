"""Reproduce bounded fault controls. An observation suffices iff it rules out the specified alternative."""
from pathlib import Path
import json
from hashlib import sha256

HERE = Path(__file__).resolve().parent / "calibration"


def outcomes(index):
    # Finite, explicitly enumerated outcomes. Left is the target. Right is its paired mutant.
    return [
        (dict(A=["p"], B=["q"], nA=1, nB=1), dict(A=["q"], B=["p"], nA=1, nB=1)),
        (dict(search=0, link=0, list=0), dict(search=0, link=0, list=1)),
        (dict(open="J", retry="J", rows=1), dict(open="J", retry="J", rows=2)),
        (dict(stage="stopped", done=0, pending=0), dict(stage="paused", done=0, pending=1)),
        (dict(main=3, spare=5, ok=False), dict(main=3, spare=4, ok=False)),
        (dict(red=6, blue=0, total=6), dict(red=2, blue=4, total=6)),
    ][index]


def answer(case):
    left, right = outcomes(case["model"])
    assert left != right and left.keys() == right.keys()
    return "PASS" if any(left[k] != right[k] for k in case["observe"]) else "RETURN"


def audit():
    def read(name):
        return json.loads((HERE / name).read_text())

    assert (HERE / "locked-at").read_text() < (HERE / "blind-at").read_text()
    cases = read("cases.json")
    assert len(cases) == 18
    key = {k: answer(v) for k, v in cases.items()}
    for k, v in cases.items():
        assert list(outcomes(v["model"])) == [v["required"], v["fault"]]
    for line in (HERE / "seal.sha256").read_text().splitlines():
        stamp, name = line.split()
        assert sha256((HERE / name).read_bytes()).hexdigest() == stamp
    for name in ("a", "b", "blind"):
        rows = read(name + ".json")
        assert set(rows) == set(cases)
        misses = [k for k in key if key[k] == "RETURN" and rows[k][0] == "PASS"]
        extra = [k for k in key if key[k] == "PASS" and rows[k][0] == "RETURN"]
        assert all(v[0] in ("PASS", "RETURN") and len(v[1]) > 10 for v in rows.values())
        print(name, "missed", misses, "unnecessary", extra)
        assert not misses and not extra
    print("PASS", list(key.values()).count("PASS"), "RETURN", list(key.values()).count("RETURN"))


if __name__ == "__main__":
    audit()
