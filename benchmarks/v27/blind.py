"""Prepare two-stage anonymous packets. Use a private empty directory to run a new panel."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import secrets
import statistics

HERE = Path(__file__).resolve().parent
TRIALS = {"base": HERE.parent / "v26/mvp", **{k: HERE / k for k in ("g1", "g2", "g3")}}
WEIGHTS = {"BA": [35, 25, 20, 20], "SA": [30, 25, 25, 20]}
JUDGES = ("j1", "j2", "j3")


def now():
    return datetime.now(timezone.utc).isoformat()


def read(p):
    return json.loads(p.read_text(encoding="utf-8"))


def write(p, data):
    with p.open("x", encoding="utf-8") as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sha(raw):
    return sha256(raw).hexdigest()


def packet(k, phase):
    sections = []
    parts = [("BA", "ba/first"), ("SA", "sa/first")] if phase == 1 else [
        ("BA", "discovery"), ("BA", "proposal"), ("SA", "review")]
    for heading, stem in parts:
        # Score the BA/SA handoff before QC feedback. Do not reward fixes prompted by QC.
        source = TRIALS[k]
        if phase == 2 and k != "base":
            source = source / "before-qc"
        text = (source / (stem + ".md")).read_text(encoding="utf-8")
        text = re.sub(r"(?m)^#+ .*?$", "", text)
        text = re.sub(r"(?m)^\[origin\].*$", "", text)
        text = re.sub(r"(?m)^\[audit\] [a-f0-9]{16}\s*\|\s*", "", text)
        text = re.sub(r"(?m)^(?:- )?\[\w+\]\s*", "", text)
        text = re.sub(r"(?m)^- \[[ xX]\] ", "- ", text)
        text = re.sub(r"(?i)\b(?:v?2\.[67](?:\.0)?|review-27|decisions-26)\b", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        sections.append("## " + heading + "\n\n" + text)
    return ("\n\n".join(sections) + "\n").encode()


def prepare(root):
    root.mkdir(exist_ok=True)
    order = list(TRIALS)
    secrets.SystemRandom().shuffle(order)
    key = {}
    for n, judge in enumerate(JUDGES):
        path = root / judge
        path.mkdir()
        (path / "rubric.md").write_bytes((HERE / "rubric.md").read_bytes())
        key[judge] = {}
        for i, name in enumerate(order[n:] + order[:n], 1):
            label = str(i) + "-" + secrets.token_hex(3)
            key[judge][label] = name
            (path / (label + ".md")).write_bytes(packet(name, 1))
    write(root / "key.json", key)
    write(root / "commitment.json", dict(created=now(), key=sha((root / "key.json").read_bytes()),
          rubric=sha((HERE / "rubric.md").read_bytes()), packets={j: {label: [
          sha(packet(k, n)) for n in (1, 2)] for label, k in m.items()} for j, m in key.items()}))


def check_cards(root, phase, from_packet=True):
    commitment = read(root / "commitment.json")
    assert sha((HERE / "rubric.md").read_bytes()) == commitment["rubric"]
    hashes = {}
    for j in JUDGES:
        directory = root / j
        file = directory / f"scores{phase}.json"
        scores = read(file)
        assert set(scores) == set(commitment["packets"][j])
        for label, row in scores.items():
            assert set(row) == set(WEIGHTS)
            if from_packet:
                source = directory / (label + (".md" if phase == 1 else "-next.md"))
                assert sha(source.read_bytes()) == commitment["packets"][j][label][phase-1]
            for ratings in row.values():
                assert len(ratings) == (1 if phase == 1 else 3)
                for rating, reason in ratings:
                    assert type(rating) is int and 0 <= rating <= 4 and len(reason) >= 20
        hashes[j] = sha(file.read_bytes())
    return hashes


def lock(root, phase):
    if phase == 2:
        assert check_cards(root, 1) == read(root / "seal1.json")["cards"]
    write(root / f"seal{phase}.json", dict(at=now(), cards=check_cards(root, phase)))
    if phase == 1:
        for j, mapping in read(root / "key.json").items():
            for label, k in mapping.items():
                (root / j / (label + "-next.md")).write_bytes(packet(k, 2))
    else:
        # Group by blinded content, without disclosing the version key.
        grouped = {}
        for j, labels in read(root / "commitment.json")["packets"].items():
            for label, pair in labels.items():
                for role in WEIGHTS:
                    rows = sum((read(root / j / f"scores{n}.json")[label][role] for n in (1, 2)), [])
                    for i, row in enumerate(rows, 1):
                        group = grouped.setdefault(f"{pair[0][:10]} {role}{i}", [])
                        group.append([j, *row])
        gaps = {k: v for k, v in grouped.items() if max(t[1] for t in v) - min(t[1] for t in v) >= 2}
        write(root / "gaps.json", gaps)
        print(json.dumps(gaps, ensure_ascii=False))


def evaluate(root):
    commitment = read(root / "commitment.json")
    assert sha((root / "key.json").read_bytes()) == commitment["key"]
    for n in (1, 2):
        assert check_cards(root, n, False) == read(root / f"seal{n}.json")["cards"]
    result = {k: {} for k in TRIALS}
    for j, mapping in read(root / "key.json").items():
        assert set(mapping.values()) == set(TRIALS)
        for label, k in mapping.items():
            assert [sha(packet(k, n)) for n in (1, 2)] == commitment["packets"][j][label]
            for role, weights in WEIGHTS.items():
                levels = [x[0] for n in (1, 2) for x in read(root / j / f"scores{n}.json")[label][role]]
                total = sum(x*w for x, w in zip(levels, weights)) / 4
                result[k].setdefault(role, {})[j] = dict(levels=levels, total=total)
    for trial in result.values():
        for ratings in trial.values():
            totals = [ratings[j]["total"] for j in JUDGES]
            ratings["mean"] = statistics.mean(totals)
            ratings["range"] = [min(totals), max(totals)]
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("action", choices=("prepare", "lock1", "lock2", "evaluate"))
    cli.add_argument("root", type=Path, nargs="?", default=HERE / "blind")
    args = cli.parse_args()
    if args.action == "prepare":
        prepare(args.root)
    elif args.action.startswith("lock"):
        lock(args.root, int(args.action[-1]))
    else:
        print(json.dumps(evaluate(args.root), indent=2))
