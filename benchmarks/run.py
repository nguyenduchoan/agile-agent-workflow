"""Run the routing corpus with a clean baseline policy, independently of any trial outputs."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts"))
import workflow  # noqa: E402


def evaluate():
    policy = workflow.Policy(dict(architecture_directory="architecture", task_directory="tasks"), "benchmark")
    rows = []
    for domain, title, scopes, *expected in json.loads((HERE / "routes.json").read_text(encoding="utf-8")):
        result = workflow.classify(title, scopes, policy)
        actual = [result[k] for k in ("route", "mode", "discovery")]
        rows.append(dict(domain=domain, expected=expected, actual=actual,
                         roles=result["roles"], passed=actual == expected))
    return rows


if __name__ == "__main__":
    rows = evaluate()
    print(json.dumps(rows, indent=2))
    sys.exit(int(not rows or not all(row["passed"] for row in rows)))
