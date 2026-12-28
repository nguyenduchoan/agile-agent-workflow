"""Verify recorded first reads, pre-implementation timing, worksheet and comparison data."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from metrics import report
from route_check import compare, ROOT, SCRIPTS

sys.path.insert(0, str(ROOT / SCRIPTS))
import workflow as wf  # noqa: E402

HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def expect(condition, label):
    if not condition:
        raise ValueError(label)


def audit():
    hashes = set()
    main = HERE / "mvp"
    record = read(main / "run.json")
    for folder in [main, *(HERE / "samples").iterdir()]:
        pair = {}
        for role in ("ba", "sa"):
            item = read(folder / role / "receipt.json")
            path = folder / role / "first.md"
            expect(wf.seal(role.upper(), role, item["brief"], path) == item, str(path))
            expect(item["sha256"] not in hashes, "reused first read")
            hashes.add(item["sha256"])
            pair[role.upper()] = item
        expect(pair["BA"]["brief"] == pair["SA"]["brief"], str(folder))
        if folder == main:
            expect(record["independent"] == pair, "registered receipts")
        if folder.name in ("g2", "g3", "mvp"):
            expect(pair["BA"]["brief"] == record["title"], "identical repeated brief")
    expect(len(hashes) == 10, "five distinct pairs")
    events = record["events"]
    plan = record["qc_plan"]
    expect(plan["ba"] == record["reviewed"]["BA"], "current BA proof")
    expect(plan["sha256"] == sha256((main / "qc/plan.md").read_bytes()).hexdigest(), "plan hash")
    expect(events[0]["at"] <= plan["at"] < next(e["at"] for e in events if e.get("to_role") == "DEV"),
           "QC planning order")
    expect(record["checks"]["QC"]["owner"] == plan["owner"], "QC changed")
    meta, body = wf.parse_task((main / "worksheet.md").read_text(encoding="utf-8"))
    proof = wf.delivery_proof(meta, body, "QC", discovery=True)
    wf.quality_review(record, wf.delivery_sections(body), proof)
    expect(read(HERE / "routes-result.json") == compare(), "routing results")
    expect(read(HERE / "metrics.json") == report({}), "metrics")
    expect(sha256((HERE / "rubric.md").read_bytes()).hexdigest() ==
           "2ba9bbe6d0afed2d3aad8438345c82c8e4dc64f8697f66c892e5ee3733917fe0", "rubric changed")
    print("PASS: 10 first reads, QC timing and identity, worksheet, routing, measures and rubric")


if __name__ == "__main__":
    audit()
