"""Run with Python 3 from this directory or its parent. Reads files only."""
import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
snap = here / "snapshots"

def check(b, note):
    if not b:
        raise RuntimeError(note)
    print("OK  " + note)


def digest(x):
    return hashlib.sha256(json.dumps(x).encode()).hexdigest()


def sections(md):
    raw = md.read_text()
    raw = re.sub(r"^[ \t]*(```|~~~)[^\n]*\n.*?^[ \t]*\1[^\n]*$", "", raw, flags=re.M | re.S)
    return {key: content.strip() for key, content in re.findall(
        r"^### ([A-Z]+\.\w+)[ \t]*\n(.*?)(?=^#{1,3} |\Z)", raw, re.M | re.S)}


def evidence(role, fields):
    items = []
    for key,value in fields.items():
        if key.startswith(role+"."):
            if key == "BA.criteria":
                value = re.sub(r"(?m)^- \[[xX]\]", "- [ ]", value)
            items.append((key,value))
    return digest(sorted(items))


def read(i):
    state = next(snap.glob(f"{i:02d}-*.json"))
    return json.loads(state.read_text())["tasks"]["mvp"], sections(state.with_suffix(".md"))


for line in (snap/"observations.tsv").read_text().splitlines():
    _,path,sha = line.split("\t")
    check(hashlib.sha256((snap/path).read_bytes()).hexdigest() == sha, path)
events = json.loads((here/"stages/events.json").read_text())
before = read(1)[1]
for i,event in enumerate(events,1):
    t,f = read(i)
    check(t["events"] == events[:i], f"event {i}")
    if event["event"] == "domain-discovery":
        rev = event["revision"]
        first = t["domain_discovery"][rev-1]["snapshot"]["fields"]
        check(all(f[k] == v for k,v in first.items()), "discovery matches stored answers")
        if rev == 1:
            check({k:v for k,v in f.items() if k not in first} ==
                  {k:v for k,v in before.items() if k not in first}, "later answers unchanged before selection")
    if event["event"] == "handoff" and event["to_role"] == "SA":
        snapshot = t["domain_discovery"][-1]["snapshot"]["fields"]
        check(all(f[k] == v for k,v in snapshot.items()), "BA handoff matches discovery")
    if event["event"] == "business-review" and event["decision"] == "PASS":
        check(digest([t["milestone"],t["title"],t["scope"],evidence("BA",f),evidence("SA",f)]) ==
              t["business_review"]["digest"], "SA decision matches current proposal and reserved paths")
    for role,sha in t["reviewed"].items():
        check(evidence(role,f) == sha, f"{role} reviewed fields at event {i}")
review = here/"pr-description.md"
if review.exists():
    final = sections(review)
    for role,sha in t["reviewed"].items():
        check(evidence(role,final)==sha, role+" at close")
    required = set(re.findall(r"(?m)^- \[x\] (AC-\d+)",final["BA.criteria"],re.I))
    passed = set(re.findall(r"(?m)^- (AC-\d+) PASS ",final["QC.results"]))
    check(passed == required and len(required)>0, "checked criteria match QC PASS records")
    refs = set(re.findall(r"\bAC-\d+\b",final["SA.counterexample"]))
    check(refs and refs <= set(re.findall(r"\bAC-\d+\b",final["QC.business"])), "QC replay references SA ACs")
