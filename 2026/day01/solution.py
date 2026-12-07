"""Advent of Code 2026 — Day 1"""

from pathlib import Path

DATA = Path(__file__).parent


def load(name: str = "input.txt") -> str:
    return (DATA / name).read_text().strip()


def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    raw = load()
    print("Part 1:", part1(raw))
    print("Part 2:", part2(raw))
