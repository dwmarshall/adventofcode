import sys

with open(sys.argv[1], "r") as file:
    total_pushes = 0
    for line in file:
        pattern, *buttons, _ = line.split()
        desired = tuple(
            [True if pattern[i] == "#" else False for i in range(1, len(pattern) - 1)]
        )
        masks: list[tuple[bool, ...]] = []
        for b in buttons:
            new_mask: list[bool] = [False] * len(desired)
            for light_number in map(int, b[1:-1].split(",")):
                new_mask[light_number] = True
            masks.append(tuple(new_mask))
        initial_state: tuple[bool, ...] = tuple([False] * len(desired))
        states: set[tuple[bool, ...]] = {initial_state}
        i: int = 0
        while desired not in states:
            i += 1
            new_states: set[tuple[bool, ...]] = set()
            for s in states:
                for m in masks:
                    new_state = [x ^ y for x, y in zip(s, m)]
                    new_states.add(tuple(new_state))
            states = new_states
        total_pushes += i
    print(f"Part 1: {total_pushes}")
