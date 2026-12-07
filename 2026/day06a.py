import itertools
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

data = Path("2026/inputs/day06.txt").read_text().strip().splitlines()


graph = defaultdict(set)

for l in data:
    li, neighbors = l.split("-")[0], l.split("-")[1].split(",")
    graph[li].update(neighbors)
    for n in neighbors:
        graph[n].add(li)

corners = [li for li, neighbors in graph.items() if len(neighbors) == 2]

side_length = int(math.sqrt(len(set(graph.keys()))))


def find_paths(start, end=None, limit=None) -> list:
    if end == None and limit == None:
        print("Nope")
        sys.exit()
    queue = [start]
    paths = defaultdict(list)
    paths[start] = [start]
    while q := queue.pop(0):
        if limit != None and len(paths[q]) == limit + 1:  # limit edges
            break

        for n in graph[q]:
            if n in paths:
                continue
            queue.append(n)
            paths[n] = paths[q] + [n]
            if end != None and n == end:
                return paths[n]
    return paths


borders = list(
    filter(
        lambda b: len(b) == side_length,
        [find_paths(s, e, side_length) for s, e in itertools.combinations(corners, 2)],
    )
)

b1 = borders[0]
# adjacent border to b1
b2 = [
    b if b[0] == b1[0] else b[::-1]
    for b in borders[1:]
    if b[0] == b1[0] or b[-1] == b1[0]
][0]

# adjacent border to b2
b3 = [
    b if b[0] == b2[-1] else b[::-1]
    for b in borders[1:]
    if b != b2 and b[0] == b2[-1] or b[-1] == b2[-1]
][0]
b4 = [
    b for b in borders[1:] if b != b2 and b != b2[::-1] and b != b3 and b != b3[::-1]
][0]
b4 = b4 if b4[0] == b1[-1] else b4[::-1]

grid = [
    b1,
    *[
        [b2[r + 1]] + [None] * (side_length - 2) + [b4[r + 1]]
        for r in range(side_length - 2)
    ],
    b3,
]


def has_free_place():
    for y, row in enumerate(grid):
        for x, p in enumerate(row):
            if p == None:
                return True
    return False


placed = set(b1 + b2 + b3 + b4)
candidates = defaultdict(Counter)
for y, row in enumerate(grid):
    for x, p in enumerate(row):
        if p == None:
            continue

        neighbors = [
            (y + oy, x + ox)
            for oy, ox in [(-1, 0), (1, 0), (0, -1), (0, 1)]
            if 0 <= y + oy < len(grid)
            and 0 <= x + ox < len(grid[0])
            and grid[y + oy][x + ox] == None
        ]

        for n in graph[p] - placed:
            candidates[n].update(neighbors)


def place(x, y, li):
    grid[y][x] = li

    placed.add(li)

    neighbors = [
        (y + oy, x + ox)
        for oy, ox in [(-1, 0), (1, 0), (0, -1), (0, 1)]
        if 0 <= y + oy < len(grid)
        and 0 <= x + ox < len(grid[0])
        and grid[y + oy][x + ox] == None
    ]

    for n in graph[li] - placed:
        candidates[n].update(neighbors)

    del candidates[li]


while has_free_place():
    did_place_smth = False
    for li, coords in candidates.items():
        mc = coords.most_common(1)
        if not mc or mc[0][1] < 3:
            continue
        y, x = mc[0][0]
        place(x, y, li)

        did_place_smth = True
        break

    for y, row in enumerate(grid):
        for x, p in enumerate(row):
            if p == None:
                continue

            free_neighbors = [
                (y + oy, x + ox)
                for oy, ox in [(-1, 0), (1, 0), (0, -1), (0, 1)]
                if 0 <= y + oy < len(grid)
                and 0 <= x + ox < len(grid[0])
                and grid[y + oy][x + ox] == None
            ]
            if len(free_neighbors) != 1 or not graph[p] - placed:
                continue
            missing = list(graph[p] - placed)
            if len(missing) != 1:
                break
            missing = missing[0]
            place(free_neighbors[0][1], free_neighbors[0][0], missing)
            did_place_smth = True

    if not did_place_smth:
        print("RIP")
        break

print(grid[len(grid) // 2][len(grid[0]) // 2])
