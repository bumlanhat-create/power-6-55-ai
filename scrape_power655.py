#!/usr/bin/env python3
"""Fetch Power 6/55 history into CSV for the static web app.

Source: Xem Nhanh public statistics page. This is a third-party source and
should be checked against official Vietlott results before important use.
"""
from __future__ import annotations

import csv
import html
import re
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE_URL = "https://xemnhanh.vn/thong-ke/vietlott/power655/theo-ky"
OUTPUT = Path("data/power655_history.csv")
ROW_RE = re.compile(
    r'<tr>\s*<td>\s*<a[^>]+/vietlott/power655/ky/(\d+)">\s*([^<]+?)\s*</a>\s*'
    r'<small>\s*Số đặc biệt:\s*(\d+)\s*</small>.*?'
    r'<td>\s*<a[^>]+>#[^<]+</a>\s*<span>\s*·\s*([^<]+?)\s*</span>',
    re.I | re.S,
)

def fetch() -> list[dict[str, str]]:
    request = Request(SOURCE_URL, headers={"User-Agent": "power-6-55-ai/1.0"})
    with urlopen(request, timeout=30) as response:
        page = html.unescape(response.read().decode("utf-8", "replace"))
    records = []
    seen = set()
    for draw_id, numbers_text, special, date_text in ROW_RE.findall(page):
        if draw_id in seen:
            continue
        numbers = [int(x) for x in re.findall(r"\d{1,2}", numbers_text)]
        if len(numbers) != 6 or len(set(numbers)) != 6:
            continue
        try:
            date = datetime.strptime(date_text.strip(), "%d/%m/%Y").date().isoformat()
        except ValueError:
            continue
        seen.add(draw_id)
        records.append({
            "date": date,
            "n1": f"{numbers[0]:02d}",
            "n2": f"{numbers[1]:02d}",
            "n3": f"{numbers[2]:02d}",
            "n4": f"{numbers[3]:02d}",
            "n5": f"{numbers[4]:02d}",
            "n6": f"{numbers[5]:02d}",
            "special": f"{int(special):02d}",
        })
    if not records:
        raise RuntimeError("Không đọc được dòng Power 6/55 từ nguồn dữ liệu.")
    records.sort(key=lambda row: row["date"], reverse=True)
    return records

def main() -> None:
    rows = fetch()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["date","n1","n2","n3","n4","n5","n6","special"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} draws to {OUTPUT}")

if __name__ == "__main__":
    main()
