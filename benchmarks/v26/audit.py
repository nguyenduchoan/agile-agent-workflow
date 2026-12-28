"""Verify evidence and recompute per-role and timing comparisons."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sys

from blind import HERE, evaluate, read, sha

sys.path.insert(0, str(HERE.parent / "v25"))
from metrics import summarize  # noqa: E402

sys.path.insert(0, str(HERE.parents[1] / "plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts"))
import workflow as wf  # noqa: E402


def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def audit():
    for line in (HERE / "locked").read_text().splitlines():
        fingerprint, path = line.split()
        assert sha((HERE / Path(path).name).read_bytes()) == fingerprint
    briefs = read(HERE / "briefs.json")
    short = read(HERE / "samples.json")
    expected = {k + str(i) for k, (_, n) in briefs.items() for i in range(1, n + 1)}
    assert set(short) == expected - {"g1"} and len(expected) == 20
    summary = Counter()
    seen = set()
    for key, entry in short.items():
        assert entry["brief"] == briefs[key[0]][0]
        files, receipt = entry["files"], entry["receipt"]
        for name in ("ba/first.md", "sa/first.md", "ba/proposal.md"):
            fingerprint = receipt["sha256"][name]
            assert sha(files[name].encode()) == fingerprint and fingerprint not in seen
            seen.add(fingerprint)
        assert stamp(receipt["sealed"]) <= stamp(entry["released"]) <= stamp(entry["reviewed"])
        verdict = files["sa/review.md"].splitlines()[0].strip()
        assert verdict in ("PASS", "RETURN", "BLOCK")
        summary[verdict] += 1
    folder = HERE / "mvp"
    run = read(folder / "run.json")
    assert run["title"] == briefs["g"][0] and run["quality_version"] == 26
    assert stamp((HERE / "lock-time").read_text().strip()) < stamp(run["created_at"])
    for role in ("ba", "sa"):
        assert sha((folder / role / "first.md").read_bytes()) == run["independent"][role.upper()]["sha256"]
    meta, body = wf.parse_task((folder / "worksheet.md").read_text(encoding="utf-8"))
    assert meta["title"] == run["title"]
    sections = wf.delivery_sections(body)
    for name in ("discovery", "proposal", "review", "development", "qc"):
        for key, value in wf.delivery_sections((folder / (name + ".md")).read_text(encoding="utf-8")).items():
            assert value == sections[key].replace("- [x] AC-", "- [ ] AC-")
    for role in ("SA", "QC"):
        wf.require_reading(run, sections, role)
    assert wf.check_consequence(run, sections, wf.ROLES) == run["evidence_level"]
    scores = evaluate(HERE / "blind")
    versions = {k: {case: summarize(HERE.parent / ("v" + k) / case)
                    for case in ("mvp", "clock")} for k in ("25", "26")}
    return dict(versions=versions, short=summary, scores=scores)


if __name__ == "__main__":
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
