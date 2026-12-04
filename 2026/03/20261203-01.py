import sys
from itertools import combinations

trees: set[tuple[int, int]] = set()


def is_square(u: tuple[int, int], v: tuple[int, int]) -> bool:
    if u[0] == v[0] or u[1] == v[1]:
        return False
    p1 = (min(u[0], v[0]), min(u[1], v[1]))
    if p1 not in trees:
        return False
    p2 = (min(u[0], v[0]), max(u[1], v[1]))
    if p2 not in trees:
        return False
    p3 = (max(u[0], v[0]), min(u[1], v[1]))
    if p3 not in trees:
        return False
    p4 = (max(u[0], v[0]), max(u[1], v[1]))
    if p4 not in trees:
        return False
    return p4[0] - p1[0] == p4[1] - p1[1]


with open(sys.argv[1], "r") as file:
    for r, line in enumerate(file):
        for c, cell in enumerate(line):
            if cell == "#":
                trees.add((r, c))

squares = sum(1 if is_square(p1, p2) else 0 for p1, p2 in combinations(trees, 2))

print(f"Part 1: {squares // 2}")
