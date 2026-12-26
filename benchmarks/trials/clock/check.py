"""Chạy bằng python3 -B check.py trong thư mục clock-qc."""
from pathlib import Path
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def load_display(version):
    src = ROOT / version / "src"
    print(f"Kiểm thử có sẵn của {version}", flush=True)
    subprocess.run(
        [sys.executable, "-B", "-S", "-m", "unittest", "-v", "test_countdown"],
        cwd=src, check=True,
    )
    return run_path(str(src / "countdown.py"))["display"]


def main():
    before = load_display("original")
    after = load_display("change")
    # Tạo đầu vào từ từng cặp phút, giây hợp lệ, không tách thời lượng như mã nguồn.
    errors = {"original": [], "change": []}
    print("Giây | Bản gốc | Bản sửa | Mong đợi")
    for minute in range(101):
        for second in range(60):
            duration = minute * 60 + second
            expected = f"{minute:02d}:{second:02d}"
            old, new = before(duration), after(duration)
            if duration in (0, 59, 60, 61, 119, 120, 121, 5999, 6000, 6059):
                print(f"{duration:4} | {old:7} | {new:7} | {expected}")
            for version, value in (("original", old), ("change", new)):
                if value != expected:
                    errors[version].append((duration, value, expected))

    for version, display in (("original", before), ("change", after)):
        print(f"{version} sai {len(errors[version])}/6060, tối đa 5 lỗi đầu: {errors[version][:5]}")
        try:
            display(-1)
        except ValueError:
            print(f"{version} từ chối -1 bằng ValueError")
        else:
            raise AssertionError(f"{version} chấp nhận -1")
    if errors["original"] != [(60, "00:60", "01:00")] or errors["change"]:
        raise AssertionError("Chưa tái hiện đúng lỗi gốc hoặc bản sửa còn sai.")
    print("Đạt. Đã tái hiện lỗi trên bản gốc và xác nhận bản sửa.")


if __name__ == "__main__":
    main()
