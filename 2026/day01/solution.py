# https://adventofcode.com/2026/day/1
"""Advent of Code 2026 - Day 1: Dusty Shed"""

from collections import Counter
from math import prod
from pathlib import Path

DATA = Path(__file__).parent


def load(name: str = "input.txt") -> str:
    return (DATA / name).read_text().strip()


def part1(data: str) -> int:
    ranked = Counter(int(x) for x in data.split()).most_common()
    return prod(value for value, _ in ranked[:3])


def part2(data: str) -> int:
    ranked = Counter(int(x) for x in data.split()).most_common()
    return prod(value for value, _ in ranked[-3:])


if __name__ == "__main__":
    raw = load()
    print("Part 1:", part1(raw))
    print("Part 2:", part2(raw))
