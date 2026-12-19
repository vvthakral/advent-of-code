# Advent of Code

My solutions for [Advent of Code](https://adventofcode.com/).

## Progress (2026)

| Day | Puzzle | Part 1 | Part 2 |
|---|---|---|---|
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | done | done |

## Structure

```text
YYYY/
  dayXX/
    input.txt      # puzzle input (gitignored by default)
    sample.txt     # example from the puzzle statement
    solution.py    # part 1 & 2
```

## Getting started

```bash
# copy a day template
cp -r templates/dayNN 2026/day01

# run a solution (reads input.txt next to the script)
python 2026/day01/solution.py
```

## Notes

- Puzzle inputs are personal — keep `input.txt` out of git (see `.gitignore`).
- Sample inputs from the puzzle text are fine to commit.
- This repo has my own code only. It has no puzzle text and no personal inputs, as the [AoC FAQ](https://adventofcode.com/about) asks.
- Run tests with `pytest` from a day folder.
