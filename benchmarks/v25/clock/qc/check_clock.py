"""Independent, fixed-output checks for countdown.display."""
import argparse
from hashlib import sha256
from pathlib import Path
from runpy import run_path

CASES = (
    ("AC-1", 59, "00:59"),
    ("AC-1", 60, "01:00"),
    ("AC-1", 61, "01:01"),
    ("AC-1", 61, "01:01"),
    ("AC-1", 60, "01:00"),
    ("AC-1", 59, "00:59"),
    ("AC-2", 0, "00:00"),
    ("AC-2", 1, "00:01"),
    ("AC-2", 119, "01:59"),
    ("AC-2", 120, "02:00"),
    ("AC-2", 121, "02:01"),
    ("AC-2", 3599, "59:59"),
    ("AC-2", 3600, "60:00"),
    ("AC-2", 5999, "99:59"),
    ("AC-2", 6000, "100:00"),
    ("AC-2", 6001, "100:01"),
    ("AC-2", -1, ValueError),
    ("AC-2", 0, "00:00"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path, nargs="?", default=Path("src"))
    source = parser.parse_args().source_dir / "countdown.py"
    print(f"{source} sha256={sha256(source.read_bytes()).hexdigest()}")
    display = run_path(str(source))["display"]
    passed = 0
    for number, (criterion, seconds, expected) in enumerate(CASES, start=1):
        try:
            result = display(seconds)
        except Exception as error:
            observed = f"raised {error!r}"
            ok = expected is ValueError and isinstance(error, ValueError)
        else:
            observed = repr(result)
            ok = isinstance(result, str) and result == expected
        target = "raises ValueError" if expected is ValueError else repr(expected)
        print(f"{number:02d} {criterion} display({seconds}) expected={target} "
              f"actual={observed} {'PASS' if ok else 'FAIL'}")
        passed += ok
    print(f"total={len(CASES)} passed={passed} failed={len(CASES) - passed}")
    return 0 if passed == len(CASES) == 18 else 1


if __name__ == "__main__":
    raise SystemExit(main())
