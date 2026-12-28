"""Kiểm tra display trên thư mục mã nguồn được chỉ định."""

import argparse
from pathlib import Path
import sys


CASES = (
    (59, "00:59"),
    (60, "01:00"),
    (61, "01:01"),
    (0, "00:00"),
    (1, "00:01"),
    (9, "00:09"),
    (10, "00:10"),
    (75, "01:15"),
    (119, "01:59"),
    (120, "02:00"),
    (121, "02:01"),
    (3599, "59:59"),
    (3600, "60:00"),
    (5999, "99:59"),
    (6000, "100:00"),
    (6001, "100:01"),
    (-1, ValueError),
    (-60, ValueError),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path)
    args = parser.parse_args()
    if not (args.src / "countdown.py").is_file():
        parser.error("Thiếu countdown.py trong thư mục nguồn")
    sys.path.insert(0, str(args.src.resolve()))
    from countdown import display

    failures = 0
    for seconds, expected in CASES:
        try:
            value = display(seconds)
        except Exception as error:
            actual = type(error).__name__
            passed = expected is ValueError and isinstance(error, ValueError)
        else:
            actual = repr(value)
            passed = isinstance(value, str) and value == expected

        if passed:
            print(f"ĐẠT display({seconds}) = {actual}")
        else:
            failures += 1
            want = "ValueError" if expected is ValueError else repr(expected)
            print(f"LỖI display({seconds}) cần {want}, nhận {actual}")

    print(f"Đạt {len(CASES) - failures}/{len(CASES)} ca, lỗi {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
