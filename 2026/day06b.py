import itertools
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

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
                print("That cant be right", p, y, x, graph[p], missing, free_neighbors)
                break
            missing = missing[0]
            place(free_neighbors[0][1], free_neighbors[0][0], missing)
            did_place_smth = True

    if not did_place_smth:
        print("Couldnt place anything")
        break


def find_light(g, li):
    for y, row in enumerate(g):
        for x, l in enumerate(row):
            if li == l:
                return y, x
    return None


def check(g):
    l1y, l1x = find_light(g, "1")
    oy, ox = 47 - l1y, 30 - l1x

    l2y, l2x = find_light(g, "2")
    l3y, l3x = find_light(g, "3")

    target_y, target_x = find_light(g, "2026")
    translated_target_y = target_y + oy
    translated_target_x = target_x + ox

    return (
        (
            l1y - l2y == 47 - 29
            and l1x - l2x == 30 - 59
            and l1y - l3y == 47 - 56
            and l1x - l3x == 30 - 35
        ),
        translated_target_y,
        translated_target_x,
    )


npg = np.array(grid)

for rot in range(0, 4):
    checks = [
        check(np.rot90(npg, k=rot)),
        check(np.fliplr(np.rot90(npg, k=rot))),
        check(np.flipud(np.rot90(npg, k=rot))),
        check(np.fliplr(np.flipud(np.rot90(npg, k=rot)))),
    ]
    for c in checks:
        if c[0]:
            print("res", str(c[1]) + "," + str(c[2]))
            sys.exit()
