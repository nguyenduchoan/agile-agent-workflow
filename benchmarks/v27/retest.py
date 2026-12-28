"""Run all products in disposable directories. Review test sources before running."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PY = [sys.executable, "-B"]
CASES = {
    "g1": ["app/tests/model.test.js", "app/tests/ui.test.js"],
    "g2": ["app/test/book.test.mjs", "app/test/view.test.mjs"],
    "g3": ["app/tests/book.test.js", "app/tests/viewer.test.js"],
}


def run(root, args, expected=0, output=None):
    result = subprocess.run(args, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode != expected or (output and output.read_bytes() != result.stdout):
        raise RuntimeError(str(args) + "\n" + result.stdout.decode(errors="replace"))


def clock(root, folder):
    for name in ["original", "change"]:
        shutil.copytree(folder / name, root / name)
    shutil.copyfile(folder / "qc/check.py", root / "check.py")
    run(root, PY + ["check.py", "original/src"], 1, folder / "qc/baseline.txt")
    run(root, PY + ["check.py", "change/src"], 0, folder / "qc/after.txt")
    run(root, PY + ["-m", "unittest", "discover", "-s", "change/src"])


def product(root, folder):
    shutil.copytree(folder / "app", root / "app")
    shutil.copytree(folder / "qc-scripts", root / ".local/agent-runs/qc")
    run(root, ["node", "--test", *CASES[folder.name]])
    run(root, CHECKS[folder.name])


CHECKS = {
    "g2": PY + [".local/agent-runs/qc/check.py"],
    "g1": ["node", "--test", ".local/agent-runs/qc/qc.test.mjs"],
    "g3": ["node", "--test", ".local/agent-runs/qc/check.test.js"],
}


if __name__ == "__main__":
    for k in sys.argv[1:] or ["c1", "c2", "c3", *CASES]:
        if k not in ["c1", "c2", "c3", *CASES]:
            raise ValueError(k)
        with tempfile.TemporaryDirectory() as temp:
            (product if k in CASES else clock)(Path(temp), HERE / k)
            print(k, "PASS")
