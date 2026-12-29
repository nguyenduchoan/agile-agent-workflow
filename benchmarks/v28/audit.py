"""Verify immutable records and reconstruct the measures. Never run commands from an agent note."""
from datetime import datetime
import hashlib
from pathlib import Path
import sys

import blind
import compare
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from replay import load, validate, verify_archive, wf  # noqa: E402


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dt(s):
    return datetime.fromisoformat(s.strip().replace("Z", "+00:00"))


def files(root, *names):
    return {path.relative_to(root).as_posix(): path for name in names
            for path in (root / name).rglob("*") if path.is_file() and "__pycache__" not in path.parts}


def trial(label):
    path = HERE / label
    mvp = label == "mvp"
    record = load(path / "run.json")
    events = record["events"]
    names = [x["event"] for x in events]
    expected = load(HERE / "briefs.json")[label]
    validate(record["title"] == expected, label + " brief")
    inputs = files(path, "app", "docs") if mvp else files(path / "change", "src")
    verify_archive(path, record, inputs)
    prepared = names.index("prepare-close")
    elapsed = [(dt(events[n]["at"]) - dt(events[0]["at"])).total_seconds() for n in (prepared, -1)]
    metrics = dict(prepare_s=elapsed[0], close_s=elapsed[1], mode=record["mode"],
                   handoffs=names.count("handoff"), discovery=names.count("domain-discovery"),
                   worksheet_words=len((path / "worksheet.md").read_text().split()), tokens=None)
    qc = path / "qc"
    if not mvp:
        validate(not metrics["handoffs"] and not metrics["discovery"] and record["mode"] == "LIGHT", label)
        validate(dt((qc / "sealed").read_text()) <= dt(events[0]["at"]), "clock plan time")
        for role in ("ba", "sa"):
            validate("LIGHT" in (path / role / "observation.md").read_text(), label + " " + role)
        for line in (qc / "lock.sha256").read_text().splitlines():
            value, name = line.split()
            validate(sha(qc / name) == value, label + " plan")
        for name, p in files(path / "original", "src").items():
            validate(sha(p) == sha(HERE.parent / "v27/c1/original" / name), "clock fixture")
        return metrics

    for role in ("BA", "SA"):
        r = path / role.lower()
        receipt = load(r / "receipt.json")
        validate(receipt == record["independent"][role] and receipt["brief"] == expected and
                 receipt["sha256"] == sha(r / "first.md"), "first reading " + role)
    validate(record["qc_plan"]["sha256"] == sha(qc / "plan.md"), label + " QC plan")
    validate(names.index("domain-discovery") < names.index("handoff") < names.index("qc-plan") <
             names.index("qc-review") < next(n for n, e in enumerate(events) if e.get("to_role") == "DEV"),
             "independent review order")
    opinions = [e for e in events if e["event"] == "qc-review"]
    rounds = sorted(qc.glob("attempt-*")) + [qc]
    validate(len(rounds) == len(opinions), "second opinion history")
    dev = next(e for e in events if e.get("to_role") == "DEV")
    qc_owner = record["qc_plan"]["owner"]
    validate(len({record["independent"][r]["owner"] for r in ("BA", "SA")} |
                 {dev["to"], qc_owner}) == 4, "four distinct assignments")
    validate(all(e["owner"] == qc_owner for e in opinions) and
             all(e["to"] == qc_owner for e in events if e.get("to_role") == "QC"), "same QC owner")
    validate(opinions[-1]["decision"] == "PASS" and dt(opinions[-1]["at"]) <= dt(dev["at"]),
             "second opinion before Dev")
    stages = record["stage_seals"]
    validate(set(stages) == {"BA", "SA", "QC"}, "three sealed stages")
    for stage in stages.values():
        validate(wf.digest(stage["fields"]) == stage["sha256"], "stage digest")
    validate(stages["SA"]["fields"] == load(rounds[0] / "design.json")["fields"], "SA before QC")
    validate(stages["BA"]["fields"] == {k: v for k, v in stages["SA"]["fields"].items()
                                         if k.startswith("BA.")}, "original BA (no prior SA return)")
    validate(dt(stages["BA"]["at"]) <= dt(stages["SA"]["at"]) <= dt(opinions[0]["at"]) <=
             dt(dev["at"]) <= dt(stages["QC"]["at"]), "stage order")
    for evt, folder in zip(opinions, rounds):
        packet = load(folder / "design.json")
        result = load(folder / "opinion.json")
        validate(evt["evidence"] == wf.digest(result) and evt["token"] == packet["token"] == result["token"]
                 and evt["decision"] == result["verdict"], "QC opinion")
        validate(any(e["event"] == "qc-plan" and e["sha256"] == sha(folder / "plan.md") and
                     dt(e["at"]) <= dt(evt["at"]) for e in events), "sealed plan before opinion")
        validate(packet["first"] == (path / "sa/first.md").read_text(), "SA first note")
        validate(all(packet["fields"][k] == v for k, v in load(folder / "input.json").items()), "QC BA input")
    metadata, body = wf.parse_task((path / "worksheet.md").read_text())
    wf.reviewed_delivery(record, metadata, body, "QC")
    sections = wf.delivery_sections(body)
    validate(stages["QC"]["fields"] == wf.reading(sections, "QC")["fields"], "final QC")
    wf.require_panel(record, sections)
    for role in ("SA", "QC"):
        wf.require_reading(record, sections, role)
    validate(wf.reading(sections, "SA")["fields"] == packet["fields"], "final design")
    validate(wf.decision_check(record, sections, result, (path / "sa/first.md").read_bytes()) == "PASS",
             "second opinion")
    ba = {k: v for name in ("proposal.md", "discovery.md")
          for k, v in wf.delivery_sections((path / name).read_text()).items()}
    validate(ba == {k: v for k, v in packet["fields"].items() if k.startswith("BA.")}, "BA scoring evidence")
    validate(wf.delivery_sections((path / "review.md").read_text()) ==
             {k: v for k, v in sections.items() if k.startswith("SA.")}, "SA scoring evidence")
    metrics.update(qc_returns=sum(e["decision"] == "RETURN" for e in opinions),
                   sa_returns=sum(e["event"] == "business-review" and e["decision"] == "RETURN" for e in events),
                   ac=len(wf.ac_ids(sections["BA.criteria"])))
    return metrics


def main():
    for file in ("locked.sha256", "controls/seal.sha256"):
        for line in (HERE / file).read_text().splitlines():
            digest, name = line.split()
            validate(sha(HERE / name) == digest, name)
    print("clock", trial("clock"))
    print("mvp", trial("mvp"))
    result = blind.evaluate(HERE / "blind")
    validate(json.loads(json.dumps(result)) == load(HERE / "scores.json"), "blind scores")
    validate(compare.summarize() == load(HERE / "comparison.json"), "comparison")
    validate(dt((HERE / "locked-at").read_text()) < dt(load(HERE / "blind/1/commitment.json")["at"]),
             "rubric lock")
    validate(all(len(path.read_text().split()) <= 450 for path in
                 list((HERE / "controls").glob("x*/*/first.md")) + list((HERE / "mvp").glob("*/first.md"))),
             "first reading limit")
    print("All scorecards and trial seals verified")


if __name__ == "__main__":
    main()
