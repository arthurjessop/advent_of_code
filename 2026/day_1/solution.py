"""AoC 2026 Day 1"""

with open("2026/day_1/input.txt") as f:
    ids = [int(l) for l in f.read().splitlines()]  # list of string IDs


# build a dict hash map, collating the counts of each item ID
map = {}
for id in ids:
    map[id] = map.get(id, 0)
    map[id] += 1

# sort the map from most frequent to least frequent
sorted_map = {k: v for k, v in sorted(map.items(), key=lambda kv: kv[1], reverse=True)}

# save the IDs in order of most frequent to least frequent
sorted_keys = list(sorted_map.copy().keys())

# part one wants the product of the 3 most frequent IDs
part_one_solution = sorted_keys[0] * sorted_keys[1] * sorted_keys[2]
print(f"part one solution, product of 3 most frequent IDs = {part_one_solution}")

# part two wants the product of the 3 least frequent IDs
part_two_solution = sorted_keys[-1] * sorted_keys[-2] * sorted_keys[-3]
print(f"part two solution, product of 3 least frequent IDs = {part_two_solution}")
