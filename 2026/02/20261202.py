import sys
from collections import Counter
from itertools import pairwise

COLORS: str = "roygbv"

LOOKUP: dict[str, int] = {v: i for i, v in enumerate(COLORS)}


def distance(s: str) -> int:
    d: int = 0

    for a, b in pairwise(s):
        if a == b:
            d += len(LOOKUP)
        else:
            d += (LOOKUP[b] - LOOKUP[a]) % len(LOOKUP)
    return d


def max_distance(s: str) -> int:
    d: int = 0
    spot: str = COLORS[0]

    f = Counter(s)
    # we start on the first color, so consume all of those
    d += f[spot] * len(LOOKUP)

    for c in reversed(COLORS[1:]):
        if c in f:
            # advance to the new spot
            d += (LOOKUP[c] - LOOKUP[spot]) % len(LOOKUP)
            # and add the remaining
            d += (f[c] - 1) * len(LOOKUP)
            spot = c

    return d


with open(sys.argv[1], "r") as file:
    line = file.readline()


print(f"Part 1: {distance(COLORS[0] + line)}")
print(f"Part 2: {max_distance(line)}")
