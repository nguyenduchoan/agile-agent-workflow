"""Prepare opposite orders, compare anonymous ratings and verify the revealed scores."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import secrets
import statistics

HERE = Path(__file__).resolve().parent
ROLES = {"BA": [15, 15, 10, 15, 10, 15, 10, 10], "SA": [15, 15, 15, 15, 10, 10, 10, 10]}
FIELDS = {"Đọc đầu BA": "ba/first", "Đọc đầu SA": "sa/first", "Khám phá": "discovery",
          "Đề xuất BA": "proposal", "Phản biện SA": "review"}


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def packet(version):
    result = []
    for heading, stem in FIELDS.items():
        path = HERE.parent / ("v" + version) / "mvp" / (stem + ".md")
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^### (?:BA|SA)\.\w+.*$|^# .*?$", "", text)
        text = re.sub(r"(?m)^\[audit\] [a-f0-9]{16} *\| *", "", text)
        text = re.sub(r"(?m)^\[\w+\]\s*", "", text)
        text = re.sub(r"(?m)^- \[[ xX]\] ", "- ", text)
        text = re.sub(r"\b(?:MATCH|ASSUMED|DESIGN|VALUE|LOCAL|INFERRED|UNKNOWN)\b *", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        assert not re.search(r"\b(?:v?2\.[456]|[0-9a-f]{16,}|20\d\d-\d\d-\d\d)\b", text)
        result.append("## " + heading + "\n\n" + text.strip())
    return ("\n\n".join(result) + "\n").encode()


def prepare(root):
    root.mkdir(exist_ok=True)
    versions = ["25", "26"]
    secrets.SystemRandom().shuffle(versions)
    mapping = {}
    for grader in ("j1", "j2"):
        folder = root / grader
        folder.mkdir()
        (folder / "rubric.md").write_bytes((HERE / "rubric.md").read_bytes())
        mapping[grader] = {}
        for pos, version in enumerate(versions, 1):
            label = str(pos) + "-" + secrets.token_hex(3)
            (folder / (label + ".md")).write_bytes(packet(version))
            mapping[grader][label] = version
        versions.reverse()
    write(root / "key.json", mapping)
    files = {str(p.relative_to(root)): sha(p.read_bytes()) for p in sorted(root.glob("j*/*.md"))}
    write(root / "commitment.json", dict(created=now(), key=sha((root / "key.json").read_bytes()), files=files))


def seal(root):
    commitment = read(root / "commitment.json")
    for name, h in commitment["files"].items():
        assert sha((root / name).read_bytes()) == h
    cards = {}
    for g in ("j1", "j2"):
        file = root / g / "scores.json"
        raw = read(file)
        assert set(raw) == {p.stem for p in (root / g).glob("*-*.md")}
        for item in raw.values():
            assert set(item) == set(ROLES)
            for ratings in item.values():
                assert len(ratings) == 8
                for score, reason in ratings:
                    assert type(score) is int and 0 <= score <= 4 and isinstance(reason, str) and len(reason) > 20
        cards[g] = sha(file.read_bytes())
    write(root / "sealed.json", dict(sealed=now(), cards=cards))
    gaps = []
    for left, row in read(root / "j1/scores.json").items():
        right = next(k for k in read(root / "j2/scores.json")
                     if commitment["files"]["j1/" + left + ".md"] == commitment["files"]["j2/" + k + ".md"])
        assert left[0] != right[0]
        for role in ROLES:
            for i, (a, b) in enumerate(zip(row[role], read(root / "j2/scores.json")[right][role]), 1):
                if abs(a[0] - b[0]) >= 2:
                    gaps.append([left, right, role, i, a, b])
    write(root / "disagreements.json", gaps)
    print(json.dumps(gaps, ensure_ascii=False, indent=2))


def evaluate(root):
    commitment = read(root / "commitment.json")
    sealed = read(root / "sealed.json")
    assert (root / "reconciliation.md").stat().st_size > 60
    assert sha((root / "key.json").read_bytes()) == commitment["key"]
    result = {"25": {}, "26": {}}
    for grader, mapping in read(root / "key.json").items():
        path = root / grader / "scores.json"
        assert sha(path.read_bytes()) == sealed["cards"][grader]
        assert sha((HERE / "rubric.md").read_bytes()) == commitment["files"][grader + "/rubric.md"]
        for label, version in mapping.items():
            assert sha(packet(version)) == commitment["files"][grader + "/" + label + ".md"]
            for role, weights in ROLES.items():
                row = [x[0] for x in read(path)[label][role]]
                total = sum(w * x for w, x in zip(weights, row)) / 4
                result[version].setdefault(role, {})[grader] = dict(levels=row, score=total)
    for rows in result.values():
        for row in rows.values():
            row["mean"] = statistics.mean([row[k]["score"] for k in ("j1", "j2")])
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("action", choices=("prepare", "seal", "evaluate"))
    cli.add_argument("root", type=Path, nargs="?", default=HERE / "blind")
    args = cli.parse_args()
    if args.action == "prepare":
        prepare(args.root)
    elif args.action == "seal":
        seal(args.root)
    else:
        print(json.dumps(evaluate(args.root), indent=2))
