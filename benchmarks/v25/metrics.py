"""Recompute timing, rework and visible text volume for matched delivery windows."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
RUNS = {"2.4": HERE.parent / "trials", "2.5": HERE}


def instant(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def size(paths):
    text = "\n".join(p.read_text(encoding="utf-8") for p in paths)
    # Stable lexical units, including punctuation. Never infer billed tokens from these.
    return dict(chars=len(text), utf8_bytes=len(text.encode()), lexical_units=len(re.findall(r"\w+|[^\w\s]", text)))


def usage_by_role(rows):
    if rows is None:
        return None
    if not rows:
        raise ValueError("Supply a non-empty provider export or omit that trial")
    totals = {}
    seen = set()
    for row in rows:
        role = row["role"]
        if role not in ("BA", "SA", "DEV", "QC") or not row["call_id"] or row["call_id"] in seen:
            raise ValueError("Invalid role or duplicate call")
        seen.add(row["call_id"])
        item = totals.setdefault(role, dict(input_tokens=0, output_tokens=0))
        for key in item:
            if type(row[key]) is not int or row[key] < 0:
                raise ValueError("Expected nonnegative provider token counts")
            item[key] += row[key]
    return totals


def summarize(folder, usage=None):
    record = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    events = record["events"]
    if not (record["status"] == "done" and events[0]["event"] == "start" and events[-1]["event"] == "close"):
        raise ValueError("Incomplete event window")
    start = instant(events[0]["at"])
    stage = start
    hops = []
    checkpoints = {}
    rework = []
    for event in events[1:]:
        when = instant(event["at"])
        kind = event["event"]
        if kind in ("domain-discovery", "business-review", "qc-plan", "prepare-close", "close"):
            checkpoints.setdefault(kind, []).append(int((when - start).total_seconds()))
        if kind == "handoff":
            if event.get("reason"):
                rework.append(event.get("from_role", "?") + "->" + event.get("to_role", "?"))
            hops.append([event["owner"], event["to"], int((when - stage).total_seconds())])
            stage = when
        if kind == "prepare-close":
            final = int((when - stage).total_seconds())
    texts = {}
    if folder.name == "mvp":
        for role in ("ba", "sa"):
            texts[role + "_first"] = size([folder / role / "first.md"])
        for key, names in {"ba": ["discovery", "proposal"], "sa": ["review"],
                           "dev": ["development"], "qc": ["qc"]}.items():
            texts[key] = size([folder / (n + ".md") for n in names])
    return dict(route=record["plan"]["route"], roles=record["plan"]["roles"],
                seconds_since_start=checkpoints, handoff_intervals_s=hops,
                last_owner_to_prepare_s=final, handoffs=len(hops), returns=rework,
                verified=[[e["role"], e["result"]] for e in events if e["event"] == "verify"],
                text=texts, provider_usage=usage_by_role(usage))


def report(usage):
    return {version: {name: summarize(root / name, usage.get(version, {}).get(name))
                      for name in ("clock", "mvp")} for version, root in RUNS.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usage", type=Path, help="Optional JSON provider export by version and trial")
    args = parser.parse_args()
    print(json.dumps(report(json.loads(args.usage.read_text()) if args.usage else {}), indent=2))
