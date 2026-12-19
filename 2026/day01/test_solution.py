from solution import part1, part2

# own small data, not copied from the puzzle
DATA = "1 1 1 2 2 3 3 3 3 4 5"


def test_parts():
    assert part1(DATA) == 1 * 2 * 3
    assert part2(DATA) == 2 * 4 * 5
