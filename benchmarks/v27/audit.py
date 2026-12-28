"""Verify immutable records and reconstruct the measures. Never run commands from an agent note."""
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys

import blind
import route_check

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
    mvp = label.startswith("g")
    record = load(path / "run.json")
    events = record["events"]
    names = [x["event"] for x in events]
    expected = load(HERE / "briefs.json")["full"][0 if mvp else 1]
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
            validate(sha(p) == sha(HERE.parent / "v26/clock/original" / name), "clock fixture")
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
    early = {k: v for name in ("discovery", "proposal", "review") for k, v in
             wf.delivery_sections((path / "before-qc" / (name + ".md")).read_text()).items()}
    validate(wf.reading(early, "SA")["fields"] == load(rounds[0] / "design.json")["fields"], "pre-QC evidence")
    wf.require_reading(record, early, "SA")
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


def short():
    samples = load(HERE / "samples.json")
    briefs = load(HERE / "briefs.json")
    validate(set(samples) == set("12345"), "sample size")
    outcomes = {k: Counter() for k in "abcdefg"}
    for i, group in samples.items():
        cases = dict(zip("abcdefg", briefs["repeat"] + [briefs["new"][int(i)-1]]))
        validate(group["brief"] == cases, "brief mismatch")
        for role in ("ba", "sa"):
            note = group[role]
            validate(hashlib.sha256(note["raw"].encode()).hexdigest() == note["lock"]["sha"], "short note")
            validate(json.loads(note["raw"]).keys() == cases.keys(), "first sample")
        validate(group["proposal"].keys() == group["review"].keys() == cases.keys(), "sample count")
        for k, row in group["review"].items():
            verdict = row.split()[0].strip(".,:—–-")
            validate(verdict in {"PASS", "RETURN", "BLOCK"}, "SA verdict " + verdict)
            outcomes[k][verdict] += 1
    return outcomes


def controls():
    data = load(HERE / "controls.json")
    totals = Counter()
    seen = set()
    key = json.loads(data["raw"])
    validate(hashlib.sha256(data["raw"].encode()).hexdigest() == data["sha"]["answers.json"] and
             sha(HERE / "hidden.md") == data["sha"]["hidden.md"], "private controls")
    for i, batch in data["batches"].items():
        validate(hashlib.sha256(batch["raw"].encode()).hexdigest() == data["sha"]["h" + i], "case hash")
        cases = json.loads(batch["raw"])
        validate(cases.keys() == batch["answers"].keys() and len(cases) == 10, "control verdict count")
        for k, (actual, reason) in batch["answers"].items():
            validate(key[k]["batch"] == int(i) and actual in ("PASS", "RETURN") and reason, "control batch")
            totals[key[k]["expected"] + "_" + actual] += 1
            seen.add(k)
    validate(len(seen) == len(key) == 50, "control size")
    validate(Counter(v["expected"] for v in key.values()) == {"PASS": 20, "RETURN": 30}, "labels")
    for i in range(1, 6):
        validate(sorted(v["topic"] for v in key.values() if v["batch"] == i) == list(range(1, 11)),
                 "one variant per topic per reviewer")
    return totals


def measure():
    for line in (HERE / "locked").read_text().splitlines():
        h, path = line.split()
        validate(sha(HERE / Path(path).name) == h, "frozen inputs")
    validate(blind.evaluate(HERE / "blind") == load(HERE / "scores.json"), "scores")
    p = HERE / "blind"
    validate(dt(load(p / "commitment.json")["created"]) <= dt(load(p / "seal1.json")["at"])
             <= dt(load(p / "seal2.json")["at"]), "rating order")
    routes = route_check.compare()
    validate(routes == load(HERE / "routes-result.json"), "route results")
    return dict(trials={x + n: trial(x + n) for x in "cg" for n in "123"},
                controls=controls(), short=short(), routes={k: sum(r[k] == r["expected"] for r in routes)
                                                           for k in ("2.6", "current")})


if __name__ == "__main__":
    measurements = measure()
    if "--record" in sys.argv:
        (HERE / "metrics.json").write_text(json.dumps(measurements, indent=2) + "\n", encoding="utf-8")
    validate(measurements == load(HERE / "metrics.json"), "recorded measurements")
    print(json.dumps(measurements, indent=2))
