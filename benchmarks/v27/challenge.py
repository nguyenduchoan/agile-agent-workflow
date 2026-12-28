"""Probe mechanical enforcement on a real sealed worksheet, independently of agent grading."""
import json

from audit import HERE, load, validate, wf


def probe(label):
    root = HERE / label
    record = load(root / "run.json")
    note = (root / "sa/first.md").read_bytes()
    _, body = wf.parse_task((root / "worksheet.md").read_text())
    sections = wf.delivery_sections(body)
    opinion = load(root / "qc/opinion.json")
    validate(wf.decision_check(record, sections, opinion, note) == "PASS", "valid reference")
    results = {}

    def expect(name, fn):
        try:
            fn()
        except ValueError as exc:
            results[name] = str(exc)
        else:
            raise ValueError("Unexpected acceptance " + name)

    for name, patch in [
        ("invalid-pass", dict(severity="INVALID")), ("authority-pass", dict(severity="AUTHORITY")),
        ("defer-no-limit", dict(severity="DEFER")), ("alternative-survives", dict(alternative="SURVIVES")),
        ("inconsistent", dict(consistent=False)), ("wrong-ac", dict(ac="AC-99999")),
        ("stale", dict(token="old")), ("echo", dict(wrong=opinion["finding"])),
    ]:
        expect(name, lambda: wf.decision_check(record, sections, {**opinion, **patch}, note))
    expect("changed-first", lambda: wf.decision_check(record, sections, opinion, note + b"x"))
    for role in ("BA.scope", "SA.design", "SA.checks"):
        changed = {**sections, role: sections[role] + " Changed statement."}
        expect(role, lambda: wf.require_panel(record, changed))
    for outcome in ("RETURN", "BLOCK"):
        record2 = dict(record, second_opinion=dict(record["second_opinion"], verdict=outcome))
        expect(outcome, lambda: wf.require_panel(record2, sections))
    # A reviewer could assert a false or irrelevant conclusion. No model verifies this prose.
    bad = dict(opinion, finding="The proposed solution contradicts the stated rule")
    prose = wf.decision_check(record, sections, bad, note)
    return dict(rejected=results, unsupported_prose=prose)


if __name__ == "__main__":
    print(json.dumps({k: probe(k) for k in ("g1", "g2", "g3")}, indent=2, ensure_ascii=False))
