"""Offline paired evaluation for external, private JSON inputs. No network or worktree writes.

python3 -B benchmarks/assess.py allocate /private/pairs.json > /private/order.json
python3 -B benchmarks/assess.py score /private/expectations.json /private/observations.json

Allocation takes a list of {pair, domain} objects with opaque IDs. Archive the emitted
order before assignments. Distribute one task per context, withholding the order and key.
Scoring takes an object keyed by anonymous code with {severity, critical}, then a list
of {code, verdict, severity, reason}. Missing votes remain unresolved. Keep input and
ballot files outside Git. Output counts contain no case identifiers or free text.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import secrets

VERDICT = {"CLEAR": "PASS", "DEFER": "PASS", "INVALID": "RETURN", "AUTHORITY": "BLOCK"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def allocate(pairs):
    require(isinstance(pairs, list) and pairs, "Need at least one pair")
    groups = defaultdict(list)
    seen = set()
    rng = secrets.SystemRandom()
    for row in pairs:
        require(isinstance(row, dict) and text(row.get("pair")) and text(row.get("domain")), "Invalid pair")
        require(row["pair"] not in seen, "Duplicate pair")
        seen.add(row["pair"])
        groups[row["domain"]].append(row["pair"])
    result = []
    for group in groups.values():
        rng.shuffle(group)
        arms = ["baseline", "candidate"]
        if rng.randrange(2):
            arms.reverse()
        for i, pair in enumerate(group):
            result.append({"pair": pair, "order": arms[::(-1 if i % 2 else 1)]})
    rng.shuffle(result)
    return result


def score(key, answers):
    require(isinstance(key, dict) and key and isinstance(answers, list), "Expected nonempty key and vote list")
    votes = {}
    for row in answers:
        require(isinstance(row, dict) and text(row.get("code")) and row["code"] in key, "Unknown ballot")
        require(row["code"] not in votes, "Duplicate ballot")
        require(text(row.get("severity")) and row["severity"] in VERDICT and
                VERDICT[row["severity"]] == row.get("verdict") and text(row.get("reason")),
                "Missing reason or inconsistent decision")
        votes[row["code"]] = row
    cells = {k: dict.fromkeys(("PASS", "RETURN", "BLOCK", "MISSING"), 0) for k in set(VERDICT.values())}
    ambiguous = Counter()
    critical = missed = matched = 0
    for code, row in key.items():
        require(text(code) and isinstance(row, dict) and type(row.get("critical")) is bool
                and text(row.get("severity")), "Malformed key")
        severity = row["severity"]
        vote = votes.get(code, {})
        if severity == "AMBIGUOUS":
            require(not row["critical"], "Separate ambiguous items from critical decisions")
            ambiguous[vote.get("severity", "MISSING")] += 1
            continue
        require(severity in VERDICT, "Unknown expected severity")
        expected, got = VERDICT[severity], vote.get("verdict", "MISSING")
        cells[expected][got] += 1
        matched += int(severity == vote.get("severity"))
        critical += int(row["critical"])
        missed += int(row["critical"] and got != expected)
    valid = sum(cells["PASS"].values())
    total = len(key) - sum(ambiguous.values())
    bad = total - valid
    flagged = sum(cells[k][a] for k in ("RETURN", "BLOCK") for a in ("RETURN", "BLOCK"))
    rejected = cells["PASS"]["RETURN"] + cells["PASS"]["BLOCK"]
    return dict(matrix=cells, ambiguous=dict(ambiguous), presented=total, severity_correct=matched,
                unresolved=sum(row["MISSING"] for row in cells.values()), critical=critical, critical_missed=missed,
                flagged=flagged, defective=bad, detection_rate=flagged / bad if bad else None,
                rejected=rejected, valid=valid, rejection_rate=rejected / valid if valid else None,
                false_actions={a: sum(row[a] for k, row in cells.items() if k != a) for a in cells})


def unique(items):
    result = dict(items)
    require(len(result) == len(items), "Duplicate JSON key")
    return result


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("allocate").add_argument("pairs")
    report = commands.add_parser("score")
    report.add_argument("key")
    report.add_argument("answers")
    args = parser.parse_args()
    try:
        result = allocate(load(args.pairs)) if args.command == "allocate" else score(load(args.key), load(args.answers))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
