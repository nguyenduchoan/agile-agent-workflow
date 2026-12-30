"""Offline product and fault metrics. See benchmarks/README.md for private formats."""
import argparse
from collections import Counter
import json
from pathlib import Path


def need(condition):
    if not condition:
        raise ValueError("Malformed, duplicate or unbound evidence")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def faults(key, dev, qc):
    """A broken control or an unrelated assertion cannot establish a catch."""
    need(isinstance(key, dict) and key)
    for suite in (dev, qc):
        need(isinstance(suite, dict) and suite.keys() <= key.keys())
    result = {}
    for scope in ("contract", "defensive"):
        counts = dict.fromkeys(("both", "dev_only", "qc_only", "escape", "inconclusive",
                                "clean_dev_failed", "clean_qc_failed", "critical", "critical_unresolved",
                                "dev_caught", "qc_caught"), 0)
        for code, spec in key.items():
            need(text(code) and isinstance(spec, dict) and spec.get("scope") in ("contract", "defensive")
                 and type(spec.get("critical")) is bool and text(spec.get("effect")))
            if spec["scope"] != scope:
                continue
            outcomes = []
            for name, suite in (("dev", dev), ("qc", qc)):
                if code not in suite:
                    outcomes.append(None)
                    continue
                row = suite[code]
                need(isinstance(row, dict) and row.get("clean") in ("PASS", "FAIL", "UNKNOWN")
                     and row.get("mutant") in ("PASS", "ASSERTION", "UNKNOWN"))
                counts["clean_" + name + "_failed"] += row["clean"] == "FAIL"
                if row["clean"] != "PASS" or row["mutant"] == "UNKNOWN":
                    outcomes.append(None)
                elif row["mutant"] == "ASSERTION":
                    outcomes.append(True if row.get("effect") == spec["effect"] else None)
                else:
                    outcomes.append(False)
                counts[name + "_caught"] += outcomes[-1] is True
            category = {(True, True): "both", (True, False): "dev_only", (False, True): "qc_only",
                        (False, False): "escape"}.get(tuple(outcomes), "inconclusive")
            counts[category] += 1
            if spec["critical"]:
                counts["critical"] += 1
                counts["critical_unresolved"] += category in ("escape", "inconclusive")
        total = sum(counts[k] for k in ("both", "dev_only", "qc_only", "escape", "inconclusive"))
        detected = total - counts["escape"] - counts["inconclusive"]
        result[scope] = dict(counts, scheduled=total, paired_caught=detected,
                             paired_rate=detected / total if total else None)
    return result


def product(key, ballots):
    """Never average away a missing critical outcome."""
    need(isinstance(key, dict) and key and isinstance(ballots, list))
    need(all(text(k) and type(v) is bool for k, v in key.items()))
    seen, votes = set(), {k: Counter() for k in key}
    for ballot in ballots:
        need(isinstance(ballot, dict) and text(ballot.get("judge")) and ballot["judge"] not in seen
             and isinstance(ballot.get("items"), dict) and ballot["items"].keys() <= key.keys())
        seen.add(ballot["judge"])
        for item, vote in ballot["items"].items():
            need(isinstance(vote, dict) and text(vote.get("basis"))
                 and vote.get("result") in ("PASS", "GAP", "UNKNOWN"))
            votes[item][vote["result"]] += 1
    states, critical = Counter(), Counter()
    for item, tally in votes.items():
        if tally["GAP"]:
            status = "disputed" if tally["PASS"] else "gap"
        elif not seen or tally["PASS"] < len(seen):
            status = "unverified"
        else:
            status = "supported"
        states[status] += 1
        if key[item]:
            critical[status] += 1
    return dict(reviewers=len(seen), capabilities=dict(states), critical=dict(critical))


def unique(items):
    result = dict(items)
    need(len(result) == len(items))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for name, count in (("faults", 3), ("product", 2)):
        modes.add_parser(name).add_argument("paths", nargs=count, type=Path)
    args = parser.parse_args()
    try:
        inputs = [json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique) for p in args.paths]
        print(json.dumps((faults if args.mode == "faults" else product)(*inputs), indent=2, sort_keys=True))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
