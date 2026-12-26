"""Measure close behavior on live CLI failures in disposable worktrees."""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from agile.test_workflow import WorkflowCase  # noqa: E402
from agile.support import WORKFLOW  # noqa: E402


def run(case, root, args, expected=0):
    result = subprocess.run([sys.executable, "-B", str(WORKFLOW), "--repo", str(root), *args],
                            text=True, capture_output=True, cwd=root, env=case.env)
    if result.returncode != expected:
        raise RuntimeError((args, result.returncode, result.stderr))
    return result.stderr.strip() if expected else json.loads(result.stdout)


def exercise(mode):
    case = WorkflowCase()
    case.setUp()
    try:
        root = Path(run(case, case.root, [*case.start_args(), "--mode", mode])["path"])
        args = ["--owner", "agent-a", "--id", "t1"]
        prepare = ["prepare-close", *args]
        verify = ["verify", *args, "--label", "fixture suite", "--run", sys.executable, "-B", "-c"]
        case.write(root, "src/a.py", "A=2\n")
        case.ready(root)
        if mode == "STRICT":
            case.task(root, risks="Boundary regression", rollout="Trial only", rollback="Restore fixture")
        out = {}
        for title, statement in [("failure", "raise SystemExit(1)"), ("skip", "print('OK (skipped=1)')")]:
            run(case, root, [*verify, statement], 1)
            out[title] = dict(result=case.registry()["tasks"]["t1"]["checks"]["DEV"]["result"],
                              diagnostic=run(case, root, prepare, 1))
        run(case, root, [*verify, "from src.a import A; assert A == 2"])
        case.write(root, "src/a.py", "A=3\n")
        out["modified_before_close"] = run(case, root, prepare, 1)
        run(case, root, [*verify, "from src.a import A; assert A == 3"])
        out["after_retest"] = run(case, root, prepare)["status"]
        return out
    finally:
        case.doCleanups()


if __name__ == "__main__":
    print(json.dumps({mode: exercise(mode) for mode in ["LIGHT", "STANDARD", "STRICT"]},
                     indent=2, ensure_ascii=False))
