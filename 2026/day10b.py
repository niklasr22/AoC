from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path

data = Path("2026/inputs/day10.txt").read_text().strip()
# data = """###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################
# """
regions = list(map(lambda r: [list(row) for row in r.splitlines()], data.split("\n\n")))

inv_dir = {
    "U": "D",
    "D": "U",
    "R": "L",
    "L": "R",
}

regions_instrs = 1
for region in regions:
    n = set()
    e = defaultdict(dict)
    bots = list()
    shelters = set()

    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == "#":
                continue

            n.add((y, x))
            if c == "@":
                bots.append((y, x))
            if c == "S":
                shelters.add((y, x))

            for oy, ox, dir in [(-1, 0, "U"), (1, 0, "D"), (0, 1, "R"), (0, -1, "L")]:
                if (
                    0 <= y + oy < len(region)
                    and 0 <= x + ox < len(row)
                    and region[y + oy][x + ox] != "#"
                ):
                    e[(y, x)][dir] = (oy + y, ox + x)

    print("Built grid and found", len(bots), "bots")

    paths = defaultdict(list)
    distances = {node: float("inf") for node in n}
    shelter_map = {}
    for shelter in shelters:

        # shortest paths to all reachable tiles
        queue = [(0, shelter, None, None)]
        while queue:
            d, pos, dir, prev = heappop(queue)

            if d >= distances[pos]:
                continue

            shelter_map[pos] = shelter
            distances[pos] = d
            paths[pos] = ([dir] if dir != None else []) + paths[prev]

            for dir, neighbor in e[pos].items():
                if d + 1 < distances[neighbor]:
                    heappush(queue, (d + 1, neighbor, inv_dir[dir], pos))

    b_instrs = 0
    print("Prepared baseline with A")

    b_distances = defaultdict(lambda: float("inf"))
    b_distances[tuple(bots)] = 0
    queue = [(0, tuple(bots))]
    enqueued = {tuple(bots)}
    search = 0
    visited = set()
    while queue:
        d, pos = heappop(queue)
        enqueued.discard(pos)
        search += 1

        if pos in visited:
            continue

        visited.add(pos)

        if set(pos) == shelters:  # all bots at shelter
            print("Moved with", b_distances[pos], "steps")
            b_instrs += d
            break

        for dir in ["U", "D", "L", "R"]:
            positions = tuple(e[p].get(dir) or p for p in pos)
            if positions in visited:
                continue

            tent_g = b_distances[pos] + 1
            if positions in enqueued and tent_g >= b_distances[positions]:
                continue

            b_distances[positions] = tent_g

            f = tent_g + max(distances[p] for p in positions)

            enqueued.add(positions)
            heappush(queue, (f, positions))
    print("Explored ", search, "states")

    print("Region needs", b_instrs)
    regions_instrs *= b_instrs

print("Total", regions_instrs)
