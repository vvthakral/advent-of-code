# https://adventofcode.com/2026/day/1
"""Advent of Code 2026 - Day 1: Dusty Shed"""

from collections import Counter
from math import prod
from pathlib import Path


def load_data(fname):
    return [int(x) for x in Path(fname).read_text().split()]

def find_freq(data):
    freq = {}
    for id in data:
        if id not in freq:
            freq[id]=1
        else:
            freq[id]+=1
    return sorted(freq.items(), key=lambda kv: kv[1])

def part1(freq):
    return prod(x[0] for x in freq[-3:])

def part2(freq):
    return prod(x[0] for x in freq[0:3])

if __name__ == "__main__":
    fname = "input.txt"
    data = load_data(fname)
    freq = find_freq(data)
    print("Part 1:", part1(freq))
    print("Part 2:", part2(freq))