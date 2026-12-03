# Oh joy, grids
import re

type MapGrid = list[str]


DEBUG = False


def _to_grid(map: str) -> MapGrid:
    return map.split("\n")


def _find_below(grid: MapGrid, y: int, x1: int, x2: int) -> bool:
    dist = x2 - x1
    row = y + dist
    if row > len(grid) - 1:
        if DEBUG:
            print(f"  refuse {y}")
        return False
    try:
        if grid[row][x1] == "#" and grid[row][x2] == "#":
            if DEBUG:
                print(f"  found square at row {row}")
            return True
    except IndexError:
        return False


def _process_row(grid: MapGrid, y: int) -> int:
    candidates = [m.start() for m in re.finditer("#", grid[y])]
    if DEBUG:
        print(f"y={y} candidates={candidates}")
    found = 0
    for i in range(len(candidates) - 1):
        x1 = candidates[i]
        for j in range(i + 1, len(candidates)):
            x2 = candidates[j]
            if DEBUG:
                print(f"  search {x1}-{x2}")
            if _find_below(grid, y, x1, x2):
                found += 1
    if DEBUG:
        print(f"Row {y} results in {found} squares")
    return found


def solve(map: str) -> int:
    grid = _to_grid(map)
    return sum([_process_row(grid, idx) for idx, _ in enumerate(grid)])


TEST_1 = """#...#
.....
.....
.....
#...#"""
TEST_1_2 = """#.###
.##.#
##.##
.#.#.
.##.#"""
TEST_2 = """#..#
.##.
.##.
#..#"""

TEST_5 = """#.#.#
.....
#.#.#
.....
#.#.#
"""
TEST_30 = """#####
#####
#####
#####
#####
"""

assert solve(TEST_1) == 1
assert solve(TEST_1_2) == 1
assert solve(TEST_2) == 2
assert solve(TEST_5) == 5
assert solve(TEST_30) == 30

with open("./inputs/day3.txt") as f:
    contents = f.read()
    print(f"part 1: {solve(contents)}")
