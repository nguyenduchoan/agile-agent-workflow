"""Kiểm tra countdown.display trong thư mục nguồn được chỉ định."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


CASES = (
    (59, "00:59"),
    (60, "01:00"),
    (61, "01:01"),
    (0, "00:00"),
    (75, "01:15"),
    (119, "01:59"),
    (120, "02:00"),
    (121, "02:01"),
    (5999, "99:59"),
    (6000, "100:00"),
    (-1, ValueError),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path)
    source = parser.parse_args().src / "countdown.py"
    try:
        spec = spec_from_file_location("countdown", source)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        display = module.display
    except Exception as exc:
        print(f"LỖI nạp countdown.display ({type(exc).__name__})")
        return 1

    failures = 0
    for seconds, expected in CASES:
        try:
            result = display(seconds)
        except Exception as exc:
            passed = expected is ValueError and isinstance(exc, ValueError)
            actual = type(exc).__name__
        else:
            passed = isinstance(result, str) and result == expected
            actual = repr(result)
        if passed:
            print(f"ĐẠT display({seconds}) = {actual}")
        else:
            failures += 1
            wanted = "ValueError" if expected is ValueError else repr(expected)
            print(f"LỖI display({seconds}) cần {wanted}, nhận {actual}")

    print(f"Đạt {len(CASES) - failures}/{len(CASES)} ca, lỗi {failures} ca.")
    return int(failures != 0)


if __name__ == "__main__":
    raise SystemExit(main())
