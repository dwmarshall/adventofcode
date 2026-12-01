import sys
from collections import Counter
from math import prod

with open(sys.argv[1], "r") as file:
    input = list(map(int, file.readlines()))

items = Counter(input)
sorted_items = [x[0] for x in items.most_common()]
print(f"Part 1: {prod(sorted_items[0:3])}")
print(f"Part 2: {prod(sorted_items[-3:])}")
