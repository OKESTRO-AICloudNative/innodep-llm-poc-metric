#!/usr/bin/env python3
"""poc/ 폴더의 실증 기록에서 status 가 '완료'인 것을 연도별·누적으로 센다."""
import sys
from pathlib import Path

TARGET = 5
FIRST_YEAR = 2026
REQUIRED = ["id", "title", "scenario", "year", "npu", "model", "status"]


def read_front_matter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta


def main(poc_dir):
    counted = {}
    for path in sorted(poc_dir.glob("*.md")):
        if path.name == "TEMPLATE.md":
            continue
        meta = read_front_matter(path)
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            print(f"제외: {path.name} (빠진 항목 {', '.join(missing)})", file=sys.stderr)
        elif meta["status"] == "완료":
            year = int(meta["year"])
            counted[year] = counted.get(year, 0) + 1

    total = 0
    for year in range(FIRST_YEAR, max([FIRST_YEAR, *counted]) + 1):
        total += counted.get(year, 0)
        print(f"{year}: {counted.get(year, 0)}건 (누적 {total}건)")
    print(f"누적 {total}건 / 목표 {TARGET}건")


if __name__ == "__main__":
    main(Path(__file__).resolve().parent.parent / "poc")
