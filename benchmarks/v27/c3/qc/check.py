"""Kiểm tra độc lập hàm countdown.display trong thư mục được chỉ định."""

import importlib.util
import sys
from pathlib import Path


CASES = (
    (59, "00:59"),
    (60, "01:00"),
    (61, "01:01"),
    (0, "00:00"),
    (75, "01:15"),
    (9, "00:09"),
    (10, "00:10"),
    (119, "01:59"),
    (120, "02:00"),
    (121, "02:01"),
    (3600, "60:00"),
    (5999, "99:59"),
    (6000, "100:00"),
    (-1, ValueError),
)


def main():
    if len(sys.argv) != 2:
        print("Cách chạy: python3 -B check.py src")
        return 2
    try:
        path = Path(sys.argv[1]) / "countdown.py"
        spec = importlib.util.spec_from_file_location("countdown", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        display = module.display
    except Exception as exc:
        print(f"Không nạp được countdown.display ({type(exc).__name__})")
        return 2

    failures = 0
    for seconds, expected in CASES:
        try:
            result = display(seconds)
        except Exception as exc:
            passed = expected is ValueError and isinstance(exc, ValueError)
            actual = type(exc).__name__
        else:
            passed = isinstance(result, str) and result == expected
            actual = repr(result) if isinstance(result, str) else type(result).__name__

        if passed:
            print(f"ĐẠT display({seconds}) -> {actual}")
        else:
            failures += 1
            want = "ValueError" if expected is ValueError else repr(expected)
            print(f"LỖI display({seconds}) -> {actual}, cần {want}")
    print(f"Tổng cộng {len(CASES)} ca, {failures} lỗi.")
    return int(failures > 0)


if __name__ == "__main__":
    sys.exit(main())
