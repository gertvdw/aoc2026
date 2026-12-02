FIELD = "roygbv"
DISTREV = "rvbgyo"


def _distance(field: str, cur: int, ch: str) -> tuple[int, int]:
    idx = field.index(ch)
    return 6 if idx == cur else (idx - cur) % 6, idx


def solve(program: str) -> int:
    pos = 0
    dist = 0
    for ch in program:
        trip, pos = _distance(FIELD, pos, ch)
        dist += trip
    return dist


def _rearrange(program: str) -> str:
    return "".join(sorted(program, key=lambda val: DISTREV.index(val)))


assert solve("obbvb") == 16
assert solve("roygbv") == 11
assert solve("vbgyor") == 30
assert solve("vvvvvv") == 35

assert _rearrange("rybryb") == "rrbbyy"
assert solve(_rearrange("rybryb")) == 32
assert _rearrange("vrvbvg") == "rvvvbg"
assert solve(_rearrange("vrvbvg")) == 33
assert solve(_rearrange("groovyyoyo")) == 55
assert solve(_rearrange("roygbvroygbvroygbv")) == 103

with open("./inputs/day2.txt") as f:
    contents = f.read().rstrip()
    print(f"part 1: {solve(contents)}")
    print(f"part 2: {solve(_rearrange(contents))}")
