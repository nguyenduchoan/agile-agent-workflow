"""Kiểm tra độc lập kết quả của countdown.display."""
import argparse
import re
import runpy
import sys
from pathlib import Path

CASES = (
    (59, "00:59"), (60, "01:00"), (61, "01:01"),
    (0, "00:00"), (9, "00:09"),
    (119, "01:59"), (120, "02:00"), (121, "02:01"),
    (5999, "99:59"), (6000, "100:00"), (6001, "100:01"),
)


def valid_duration(seconds, value):
    if not isinstance(value, str):
        return False
    match = re.fullmatch(r"([0-9]{2}|[1-9][0-9]{2,}):([0-5][0-9])", value)
    if match is None:
        return False
    minutes, remainder = map(int, match.groups())
    return minutes * 60 + remainder == seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path, help="Thư mục chứa countdown.py")
    path = parser.parse_args().src / "countdown.py"
    if not path.is_file():
        parser.error(f"Không tìm thấy {path}")
    display = runpy.run_path(str(path))["display"]

    failed = 0
    for seconds, expected in CASES:
        try:
            actual = display(seconds)
        except Exception as exc:
            actual = exc
        ok = actual == expected
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'} display({seconds}) "
              f"mong đợi {expected!r}, thực tế {actual!r}")

    invalid = []
    for seconds in range(6002):
        try:
            actual = display(seconds)
            if not valid_duration(seconds, actual):
                invalid.append((seconds, actual))
        except Exception as exc:
            invalid.append((seconds, exc))
    if invalid:
        failed += 1
        print(f"FAIL Quét 0–6001 giây, sai {len(invalid)}/6002, "
              f"lỗi đầu tiên {invalid[0]!r}")
    else:
        print("PASS Quét 0–6001 giây, đạt 6002/6002")

    try:
        actual = display(-1)
    except ValueError:
        print("PASS display(-1) gây ValueError")
    except Exception as exc:
        print(f"FAIL display(-1) mong đợi ValueError, thực tế {exc!r}")
        failed += 1
    else:
        print(f"FAIL display(-1) mong đợi ValueError, thực tế {actual!r}")
        failed += 1

    print(f"Số kiểm tra không đạt (tính cả lượt quét): {failed}/{len(CASES) + 2}")
    return int(failed > 0)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main())
