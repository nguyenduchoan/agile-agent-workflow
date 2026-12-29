"""Replay only fixed local commands. Fault injection is confined to temporary copies."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PY = [sys.executable, "-B"]
DEV = ["node", "--test", "app/tests/registry.test.mjs", "app/tests/ui.test.mjs"]
QC = ".local/agent-runs/qc/"


def run(root, args, expected=0):
    result = subprocess.run(args, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, timeout=45)
    if expected is not None and expected != result.returncode:
        raise RuntimeError(str(args) + "\n" + result.stdout)
    return result


def clock(root):
    folder = HERE / "clock"
    for name in ("original", "change"):
        shutil.copytree(folder / name, root / name)
    shutil.copyfile(folder / "qc/check.py", root / "check.py")
    before = run(root, PY + ["check.py", "original/src"], 1)
    assert "00:60" in before.stdout and "01:00" in before.stdout and "failures=1" in before.stdout
    assert "OK" in run(root, PY + ["check.py", "change/src"]).stdout
    run(root, PY + ["-m", "unittest", "discover", "-s", "change/src"])


REPLACE = "links[index] = [next, child];"
MUTATIONS = {
    "SA": ("registry.mjs", REPLACE,
           "updated.links = links.filter(pair => pair[1] !== child).concat([[next, child]]);"),
    "QC": ("registry.mjs", REPLACE,
           "links[links.findLastIndex(([p]) => p === parent)] = [next, child];"),
    "destination": ("registry.mjs", REPLACE,
                    REPLACE + " updated.links = links.filter(([p,c]) => p !== next || c === child);"),
    "remove": ("registry.mjs", "links.splice(index, 1);",
               "updated.links = links.filter(([p]) => p !== parent);"),
    "cycle": ("registry.mjs", "requireFact(!visiting.has(id),", "if (visiting.has(id)) return; requireFact(true,"),
    "identity": ("registry.mjs", "JSON.stringify([name, year, note])", "JSON.stringify([name, year])"),
    "write": ("app.mjs", "localStorage.setItem(key, serialized);", "localStorage.setItem(key, raw);"),
    "stale": ("app.mjs", "if (current !== raw)", "if (false)"),
}


def mvp(root):
    shutil.copytree(HERE / "mvp/app", root / "app")
    shutil.copytree(HERE / "mvp/qc-scripts", root / ".local/agent-runs/qc")
    shutil.copyfile(HERE / "mvp/probes.mjs", root / "probes.mjs")
    run(root, PY + [QC + "run.py"])
    # run.py also replays Dev. Score only the independent QC checks against each mutation.
    def independent():
        with tempfile.TemporaryDirectory() as profile:
            for group in ("trial", "before", "inspect-before", "after", "inspect-after"):
                result = run(root, ["node", "--experimental-webstorage", f"--localstorage-file={profile}/test.sqlite",
                                    QC + "checks.mjs", group], None)
                if result.returncode:
                    break
            return result

    suites = dict(Dev=DEV, QC=None, additional=["node", "probes.mjs"])
    for label, cmd in suites.items():
        baseline = run(root, cmd) if cmd else independent()
        assert baseline.returncode == 0, baseline.stdout
        if label == "additional":
            print(baseline.stdout.strip(), file=sys.stderr)
    results = {}
    for key, (name, old, new) in MUTATIONS.items():
        p = root / "app" / name
        source = p.read_text()
        assert source.count(old) == 1, (name, old)
        try:
            p.write_text(source.replace(old, new))
            run(root, ["node", "--check", str(p)])
            row = results[key] = {}
            for label, cmd in suites.items():
                result = run(root, cmd, None) if cmd else independent()
                assert result.returncode in (0, 1) and not re.search(
                    r"SyntaxError|ERR_MODULE_NOT_FOUND|ENOENT", result.stdout)
                row[label] = "detected" if result.returncode else "survived"
        finally:
            p.write_text(source)
    return results


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        clock(work)
        print(json.dumps(mvp(work), indent=2))
