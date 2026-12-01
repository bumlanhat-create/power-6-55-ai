#!/usr/bin/env python3
"""Transparent frequency-based Power 6/55 predictor for research/entertainment."""
from __future__ import annotations
import argparse
import csv
import random
from collections import Counter
from pathlib import Path

def load_draws(path: Path) -> list[dict[str, list[int]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    required = {"n1", "n2", "n3", "n4", "n5", "n6", "special"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError("CSV phải có các cột n1..n6 và special")
    draws = []
    for row in rows:
        main = [int(row[f"n{i}"]) for i in range(1, 7)]
        special = int(row["special"])
        if len(set(main)) != 6 or not all(1 <= n <= 55 for n in main):
            raise ValueError(f"Bộ số không hợp lệ: {main}")
        if not 1 <= special <= 55:
            raise ValueError(f"Số đặc biệt không hợp lệ: {special}")
        draws.append({"main": main, "special": special})
    return draws

def weighted_scores(draws):
    scores = Counter()
    total = len(draws)
    for index, draw in enumerate(draws):
        weight = 1.0 + (index + 1) / total
        for number in draw["main"]:
            scores[number] += weight
    return scores

def predict(draws, seed=None):
    rng = random.Random(seed)
    scores = weighted_scores(draws)
    remaining = set(range(1, 56))
    chosen = []
    for _ in range(6):
        candidates = sorted(remaining)
        weights = [max(scores[n], 0.01) for n in candidates]
        selected = rng.choices(candidates, weights=weights, k=1)[0]
        chosen.append(selected)
        remaining.remove(selected)
    special_counts = Counter(draw["special"] for draw in draws)
    special = max(range(1, 56), key=lambda n: (special_counts[n], scores[n] * 0.25))
    return sorted(chosen), special

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path("data/sample_draws.csv"))
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    draws = load_draws(args.data)
    numbers, special = predict(draws, args.seed)
    print("BỘ SỐ THAM KHẢO:", " - ".join(f"{n:02d}" for n in numbers))
    print("SỐ ĐẶC BIỆT THAM KHẢO:", f"{special:02d}")
    print(f"Dựa trên {len(draws)} kỳ dữ liệu; không phải dự đoán chắc chắn.")

if __name__ == "__main__":
    main()
