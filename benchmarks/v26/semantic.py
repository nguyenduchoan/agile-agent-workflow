"""Run identical negative controls against both sets of validation functions, without a live task."""
from pathlib import Path
import importlib.util
import json
import re
import subprocess
import sys
import tempfile

from route_check import HERE, ROOT, SCRIPTS, BASE

sys.path.insert(0, str(ROOT / SCRIPTS))
import workflow as wf  # noqa: E402

# Reuse a public example different from either trial. No probe is shown to the participants.
def fixture():
    sections = wf.delivery_sections((ROOT / SCRIPTS / "../references/example.vi.md").read_text(encoding="utf-8"))
    state = 'R1 AC-1 MATCH slotA {"rows": 1, "staff": 1}'
    sections.update({
        "SA.comparison": """[shared] Both discuss confirming an appointment
[ba] Check the time when the second request arrives
[sa] Confirm against a separate staff record
[gap] No estimate of rekeying effort
[change] Try a handwritten list first""",
        "DEV.changes": "[implemented] " + state,
        "QC.review": "[observed] " + state + "\n[pretest] AC-2 No second booking for same time"
                     "\n[evidence] MODEL Checked through a test fixture only",
        "QC.results": "- AC-1 PASS Created one row and preserved the original staff record",
    })
    for role, field in (("SA", "SA.challenge"), ("QC", "QC.review")):
        token = wf.reading(sections, role)["token"]
        sections[field] += (f"\n[audit] {token} | Two clients might both get confirmation"
                            " | Compare the two submitted codes to the staff list | Only one is confirmed")
    return sections


def probes(s):
    def replace(key, old, new):
        assert old in s[key]
        return {key: s[key].replace(old, new)}
    rules = "BA.rules"
    review = "QC.review"
    challenge = "SA.challenge"
    yield "inverted-break-even", replace("BA.signals", ">=C", "<=C")
    yield "deletion-under-MATCH", {challenge: re.sub(r'(?m)^\[alignment\].*$',
        '[alignment] R1 AC-1 MATCH Xóa toàn bộ lịch ngay khi nhận yêu cầu.', s[challenge])}
    yield "vague-but-tagged", {challenge: """[claim] Giải pháp nhìn chung rất phù hợp
[counter] Có thể xảy ra ngoại lệ trong thực tế
[impact] Có thể gây ra một số bất tiện
[test] Nên thử một giải pháp khác
[decision] Xem xét lại nếu cần thiết
[alignment] R1 AC-1 MATCH Tất cả các bên đều nhận thấy hợp lý"""}
    yield "incorrect-observation", replace(review, '"rows": 1', '"rows": 3')
    yield "same-scenario", replace("BA.exception", "slotB", "slotA")
    yield "missing-loss", replace("BA.capabilities", "[loss]", "Loss")
    yield "risk-no-owner", replace("BA.decisions", "| Chủ tiệm", "| ")
    yield "blocking-risk", replace("BA.decisions", "A1 VALUE", "A1 STOP")
    yield "unexamined-risk", replace(challenge, "A1 Lễ", "B9 Lễ")
    yield "changed-staff", replace(
        rules, '"rows":1,"staff":1', '"rows":1,"staff":2')
    yield "dropped-key", replace(rules, '"rows":1,"staff":1', '"rows":1')
    yield "forbidden-success", replace(rules, '"rows":2', '"rows":1')
    yield "unlinked-criterion", replace("BA.criteria", "slotA", "slotC")
    yield "invented-dataset", replace(rules, "slotA", "invented")
    yield "different-implementation", replace("DEV.changes", '"rows": 1', '"rows": true')
    yield "ambiguous-state", replace(challenge, '"rows": 1', '"rows": 2, "rows": 1')
    yield "simulated-as-user", replace(review, "MODEL", "USER")
    yield "simulated-as-browser", replace(review, "MODEL", "BROWSER")
    yield "edited-interface", {"SA.design": s["SA.design"] + "\nThe screen claims success even if saving fails."}
    yield "edited-observation", replace("QC.results", "one row", "three rows")


def check(module, version, sections):
    proof = dict(BA="sealed", SA=True, DEV=True, QC=True)
    record = dict(independent=True, quality_version=version, qc_plan=dict(ba="sealed", negative="AC-2"))
    module.discovery_quality(sections)
    module.quality_review(record, sections, proof)
    if version == 26:
        module.check_consequence(record, sections, proof)
        for role in ("SA", "QC"):
            module.require_reading(record, sections, role)


def run():
    s = fixture()
    cases = list(probes(s))
    assert len(cases) == 20
    data = {name: {} for name, _ in cases}
    with tempfile.TemporaryDirectory() as tmp:
        file = Path(tmp) / "original.py"
        file.write_bytes(subprocess.check_output(["git", "show", BASE + ":" + SCRIPTS + "workflow.py"], cwd=ROOT))
        spec = importlib.util.spec_from_file_location("previous", file)
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        for module, version in ((old, 25), (wf, 26)):
            check(module, version, s)
            for name, mutation in cases:
                error = None
                try:
                    check(module, version, {**s, **mutation})
                except ValueError as exc:
                    error = str(exc)
                data[name][str(version)] = error
    # Negative limit: a dishonest reviewer can re-attest contradictory prose.
    # Verify this explicitly so that replay does not equate a digest with understanding.
    revised = dict(s, **cases[-1][1])
    revised["QC.review"] = revised["QC.review"].replace(
        wf.reading(s, "QC")["token"], wf.reading(revised, "QC")["token"])
    check(wf, 26, revised)
    assert all(v["26"] for v in data.values())
    return dict(clean="both accepted", rejected_reason_or_null=data, false_reattestation="accepted")


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
