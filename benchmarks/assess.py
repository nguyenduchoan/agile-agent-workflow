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


def field_parity(stage, packets):
    """Check presence and symmetry before a BA or SA packet is shown to a judge."""
    anchors = {"BA.brief", "BA.scope", "BA.rules", "BA.criteria", "BA.signals",
               "BA.decisions", "BA.mock", "BA.experiment"}
    require(stage in ("BA", "SA") and isinstance(packets, list) and len(packets) >= 2,
            "Need at least two field maps for one stage")
    prefixes = ("BA.",)
    if stage == "SA":
        prefixes = ("BA.", "SA.")
        anchors.update({"SA.design", "SA.challenge", "SA.comparison", "SA.checks"})
    first = None
    for packet in packets:
        require(isinstance(packet, dict), "Expected a field map")
        fields = packet.get("fields", packet)
        require(isinstance(fields, dict) and anchors <= fields.keys(),
                "Incomplete stage evidence. A reduced planning export cannot be graded as a full reading")
        require(all(text(k) and k.startswith(prefixes) and text(v) for k, v in fields.items()),
                "Unexpected role or blank content")
        if first is None:
            first = fields
        require(fields.keys() == first.keys(), "Compared packets expose different fields")
        require(fields["BA.brief"] == first["BA.brief"], "Compared packets have different briefs")
    return dict(stage=stage, packets=len(packets), fields=len(first))




def reviewed_scores(key, opinions, arms):
    """Only unanimous, complete panels override a reviewed item in a separate analysis."""
    require(isinstance(arms, dict) and len(arms) == 2 and all(text(x) for x in arms), "Need two arms")
    frozen = {label: score(key, ballots) for label, ballots in arms.items()}
    require(isinstance(opinions, dict) and set(opinions) == {"panel", "items"}, "Missing review plan")
    panel, items = opinions["panel"], opinions["items"]
    require(isinstance(panel, list) and len(panel) >= 3 and all(text(x) for x in panel)
            and len({x.strip().casefold() for x in panel}) == len(panel), "Need distinct reviewers")
    require(isinstance(items, dict) and items and items.keys() <= key.keys(), "Unknown review item")
    selected = dict(key)
    counts = Counter()
    withheld_critical = 0
    for code, votes in items.items():
        require(isinstance(votes, dict) and votes.keys() <= set(panel), "Unknown reviewer")
        levels = set()
        for vote in votes.values():
            require(isinstance(vote, dict) and text(vote.get("reason")) and text(vote.get("severity"))
                    and vote["severity"] in (*VERDICT, "AMBIGUOUS"), "Malformed review")
            levels.add(vote["severity"])
        if votes.keys() != set(panel):
            status = "incomplete"
        elif len(levels) > 1:
            status = "split"
        elif "AMBIGUOUS" in levels:
            status = "ambiguous"
        else:
            level = next(iter(levels))
            status = "confirmed" if level == key[code]["severity"] else "changed"
            selected[code] = dict(key[code], severity=level)
        counts[status] += 1
        if status in ("incomplete", "split", "ambiguous"):
            withheld_critical += int(key[code]["critical"])
            selected[code] = dict(severity="AMBIGUOUS", critical=False)
    adjusted = {label: score(selected, ballots) for label, ballots in arms.items()}
    # A missing ballot or a withheld critical case must not silently produce a winner.
    def difference(results):
        left, right = results.values()
        if not left["presented"] or any(r["unresolved"] for r in results.values()):
            return None
        return left["severity_correct"] - right["severity_correct"]
    old, new = difference(frozen), difference(adjusted)
    return dict(frozen=frozen, reviewed=adjusted, decisions=dict(counts), reviewers=len(panel),
                reviewed_items=len(items), untouched=len(key) - len(items),
                withheld_critical=withheld_critical,
                order_reversed=None if withheld_critical or old is None or new is None else old * new < 0)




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
    review = commands.add_parser("adjudicate")
    review.add_argument("key")
    review.add_argument("opinions")
    review.add_argument("arms")
    parity = commands.add_parser("check-fields")
    parity.add_argument("stage", choices=("BA", "SA"))
    parity.add_argument("packets", nargs="+")
    args = parser.parse_args()
    try:
        if args.command == "allocate":
            result = allocate(load(args.pairs))
        elif args.command == "score":
            result = score(load(args.key), load(args.answers))
        elif args.command == "check-fields":
            result = field_parity(args.stage, [load(path) for path in args.packets])
        else:
            result = reviewed_scores(load(args.key), load(args.opinions), load(args.arms))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
