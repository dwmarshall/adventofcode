import sys
from itertools import combinations

trees: set[tuple[int, int]] = set()
all_squares: set[tuple[tuple[int, int], ...]] = set()


def check_square(u: tuple[int, int], v: tuple[int, int]) -> None:
    if u[1] == v[1]:
        return
    elif u > v:
        u, v = v, u
    run: int = v[0] - u[0]
    rise: int = v[1] - u[1]
    # form the new points
    p1 = (u[0] + rise, u[1] - run)
    p2 = (v[0] + rise, v[1] - run)
    if p1 in trees and p2 in trees:
        square = [u, v, p1, p2]
        all_squares.add(tuple(sorted(square)))


with open(sys.argv[1], "r") as file:
    for r, line in enumerate(file):
        for c, cell in enumerate(line):
            if cell == "#":
                trees.add((r, c))

for p1, p2 in combinations(trees, 2):
    check_square(p1, p2)
print(f"Part 2: {len(all_squares)}")
