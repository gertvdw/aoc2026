from collections import Counter
from math import prod

TEST = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

with open("./inputs/day1.txt") as f:
    REAL = f.read()


def solve(test=True):
    src = TEST if test else REAL
    counts = Counter([int(n) for n in src.split("\n") if n != ""]).most_common()
    top = counts[:3]
    bottom = counts[-3:]
    print(f"top: {prod([c for c, _ in top])}, bottom: {prod([c for c, _ in bottom])}")


if __name__ == "__main__":
    solve(False)
