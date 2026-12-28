"""Compare the exact same pre-labelled prompts against two local Git revisions."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCRIPTS = "plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/"
BASE = "7465f70970ef8f79e2f4d97a5b230bce79f31400"


def compare():
    rows = json.loads((HERE / "routes.json").read_text(encoding="utf-8"))
    data = [dict(case=r[0], expected=r[3:]) for r in rows]
    with tempfile.TemporaryDirectory() as temp:
        legacy = Path(temp) / "baseline.py"
        legacy.write_bytes(subprocess.check_output(["git", "show", BASE + ":" + SCRIPTS + "workflow.py"], cwd=ROOT))
        for label, file in [("2.4", legacy), ("current", ROOT / SCRIPTS / "workflow.py")]:
            spec = importlib.util.spec_from_file_location("router", file)
            wf = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(wf)
            policy = wf.Policy(dict(architecture_directory="architecture", task_directory="tasks"), "routing")
            for row, (_, title, scopes, *_) in zip(data, rows):
                result = wf.classify(title, scopes, policy)
                row[label] = [result[k] for k in ("route", "mode", "discovery")]
    return data


if __name__ == "__main__":
    result = compare()
    print(json.dumps(result, indent=2))
    sys.exit(int(not all(row["expected"] == row["current"] for row in result)))
