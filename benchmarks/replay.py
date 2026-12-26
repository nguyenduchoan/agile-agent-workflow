#!/usr/bin/env python3
"""Verify archived snapshots and exercise the current gates in disposable repositories.

No agent is called. All replay commands are fixed here, never extracted from a report.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts"
sys.path.insert(0, str(SCRIPTS))
import workflow as wf  # noqa: E402


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(test, label):
    if not test:
        raise ValueError("Mismatch: " + label)


def blob(path):
    return subprocess.check_output(["git", "hash-object", "--no-filters", str(path)], text=True).strip()


def verify_archive(folder, record, files):
    index = load(folder / "baseline.json")
    for name, path in files.items():
        index[name] = ["100755" if path.stat().st_mode & 0o100 else "100644", blob(path)]
    revision = wf.digest(index)
    validate(record["status"] == "done" and record["prepared_source"] == revision, "archived Git sources")
    for role, check in record["checks"].items():
        validate(check["source"] == revision and check["result"] == "PASS", role)
    print(folder.name, "verified archived source", revision, flush=True)


def replay(folder, root):
    record = load(folder / "run.json")
    mvp = folder.name == "mvp"
    task = record["id"]
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_TERMINAL_PROMPT="0", PYTHONDONTWRITEBYTECODE="1")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        env.pop(key, None)

    def run(*cmd, cwd=root, ok=True):
        result = subprocess.run(cmd, cwd=cwd, env=env, text=True, capture_output=True)
        if (result.returncode == 0) != ok:
            raise RuntimeError(f"Unexpected exit {result.returncode} for {cmd}\n{result.stderr}\n{result.stdout}")
        return result.stdout

    def cli(*args, cwd=root):
        return json.loads(run(sys.executable, "-B", SCRIPTS / "workflow.py", *args, cwd=cwd))

    run("git", "init", "-q", "-b", "main")
    run("git", "config", "user.name", "Benchmark")
    run("git", "config", "user.email", "fixture@example.invalid")
    run("git", "config", "core.autocrlf", "false")
    run(sys.executable, "-B", SCRIPTS / "init.py", "--repo", root, "--lang", "vi", "--guides")
    args = ["start", "--id", task, "--base", "main", "--title", record["title"]]
    for path in record["scope"]:
        args.extend(("--scope", path))
    if mvp:
        args.extend(("--milestone", "MVP", "--owner", "ba", "--ba-note", folder / "ba/receipt.json",
                     "--sa-note", folder / "sa/receipt.json"))
        files = {"app/" + p.relative_to(folder / "app").as_posix(): p
                 for p in (folder / "app").rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        files["docs/agile/architecture/overview.md"] = folder / "architecture.md"
    else:
        args.extend(("--kind", "fix", "--owner", "dev"))
        files = {p: folder / "change" / p for p in record["scope"]}
        shutil.copytree(folder / "original/src", root / "src")
        run(sys.executable, "-B", "check.py", cwd=folder)
    verify_archive(folder, record, files)
    run("git", "add", "-A")
    run("git", "commit", "-qm", "Trial baseline")
    result = cli(*args)
    validate(result["plan"]["route"] == record["plan"]["route"], "route")
    work = Path(result["path"])
    doc = work / result["document"]

    def write(values=None, **changes):
        meta, body = wf.parse_task(wf.read_text(doc))
        if values:
            previous = wf.delivery_sections(body)
            for field, value in values.items():
                old = "### " + field + "\n\n" + previous[field]
                validate(old in body, field)
                body = body.replace(old, "### " + field + "\n\n" + value, 1)
        wf.write_text(doc, wf.task_text(dict(meta, **changes), body))

    def transfer(sender, recipient):
        cli("handoff", "--id", task, "--from-owner", sender, "--to-owner", recipient,
            "--to-role", recipient.upper(), cwd=work)

    def check(owner, *command):
        proof = cli("verify", "--id", task, "--owner", owner, "--label", "replay suite", "--run",
                    *command, cwd=work)
        validate(proof["result"] == "PASS", owner + " suite")

    if mvp:
        def answers(name):
            return wf.delivery_sections(wf.read_text(folder / (name + ".md")))

        write(answers("discovery"))
        cli("domain-discovery", "--id", task, "--owner", "ba", cwd=work)
        write(answers("proposal"))
        transfer("ba", "sa")
        write(answers("review"))
        cli("business-review", "--id", task, "--owner", "sa", "--decision", "PASS",
            "--reason", record["business_review"]["reason"], cwd=work)
        transfer("sa", "dev")
        for name, source in files.items():
            (work / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, work / name)
        write(answers("development"), architecture="updated: trial architecture")
        suite = [sys.executable, "-B", "app/tests/verify.py"]
        check("dev", *suite)
        transfer("dev", "qc")
        meta, body = wf.parse_task(wf.read_text(doc))
        wf.write_text(doc, wf.task_text(meta, re.sub(r"(?m)^- \[ \] AC-", "- [x] AC-", body)))
        write(answers("qc"), status="review")
        harness = work / ".local/agent-runs/qc"
        shutil.copytree(folder / "qc-scripts", harness)
        (harness / "runtime").mkdir()
        check("qc", sys.executable, "-B", harness / "check.py")
        owner = "qc"
    else:
        tests = [sys.executable, "-B", "-m", "unittest", "discover", "-s", "src"]
        shutil.copy2(files["src/test_countdown.py"], work / "src/test_countdown.py")
        run(*tests, cwd=work, ok=False)
        shutil.copy2(files["src/countdown.py"], work / "src/countdown.py")
        meta, _ = wf.parse_task(wf.read_text(doc))
        meta.update(status="review", architecture="unchanged: display contract")
        wf.write_text(doc, wf.task_text(meta, "\n- [x] Reproduced the first minute regression and ran the fix.\n"))
        check("dev", *tests)
        owner = "dev"
    prepared = cli("prepare-close", "--id", task, "--owner", owner, cwd=work)
    validate(prepared["prepared_mode"] == record["prepared_mode"], "risk level")
    run("git", "add", "-A", cwd=work)
    run("git", "commit", "-qm", "Local replay", cwd=work)
    run("git", "merge", "--ff-only", result["branch"])
    closed = cli("close", "--id", task, "--owner", owner, cwd=work)
    validate(closed["status"] == "done", "integration")
    if mvp:
        entry = cli("status", "--all")["tasks"][task]
        validate(entry["reviewed"] == record["reviewed"], "BA, SA and Dev evidence")
        validate(entry["business_review"]["digest"] == record["business_review"]["digest"], "SA decision")
        # Only after closure, demonstrate reusing a rule in a separate task without
        # importing the trial outputs into any agent or changing the delivery snapshot.
        source = folder / "post-trial/domain.json"
        destination = root / "docs/agile/architecture/domain.json"
        shutil.copy2(source, destination)
        run("git", "add", str(destination))
        run("git", "commit", "-qm", "Post-trial knowledge fixture")
        rules = cli("knowledge")
        validate(set(v["status"] for v in rules.values()) == set(wf.TAGS), "knowledge categories")
        follow = cli("start", "--base", "main", "--id", "rule-check", "--owner", "reader",
                     "--scope", "app", "--title", "Review a changed rule", "--intent", "delta",
                     "--rule", "IDENTITY")
        validate(follow["rules"]["IDENTITY"] == wf.digest(rules["IDENTITY"]), "pinned knowledge")
        validate(follow["plan"]["route"] == "DELTA" and "milestone" not in follow, "delta routing")
        cli("cancel", "--id", "rule-check", "--owner", "reader", "--reason", "End of reuse probe",
            cwd=Path(follow["path"]))
        print("post-trial knowledge PASS", "DELTA", flush=True)
    print(folder.name, "replay PASS", prepared["prepared_mode"], closed["status"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=("clock", "mvp"))
    choice = parser.parse_args().only
    for scenario in ([choice] if choice else ["clock", "mvp"]):
        with tempfile.TemporaryDirectory(prefix="adaptive-replay-") as temp:
            replay(HERE / "trials" / scenario, Path(temp))
