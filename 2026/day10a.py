from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path

data = Path("2026/inputs/day10.txt").read_text().strip()

regions = list(map(lambda r: [list(row) for row in r.splitlines()], data.split("\n\n")))

regions_instrs = 1
for region in regions:
    n = set()
    e = defaultdict(list)
    bots = set()
    shelters = set()

    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == "#":
                continue

            n.add((y, x))
            if c == "@":
                bots.add((y, x))
            if c == "S":
                shelters.add((y, x))

            for oy, ox in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                if (
                    0 <= y + oy < len(region)
                    and 0 <= x + ox < len(row)
                    and region[y + oy][x + ox] != "#"
                ):
                    e[(y, x)].append((oy + y, ox + x))

    print("Built grid")
    instrs = 0
    for bot in bots:

        distances = {node: float("inf") for node in n}

        queue = [(0, bot)]
        while queue:
            d, pos = heappop(queue)

            if d >= distances[pos]:
                continue

            distances[pos] = d

            if pos in shelters:
                print("Moved with", d, "steps")
                instrs += d
                break

            for neighbor in e[pos]:
                if d + 1 < distances[neighbor]:
                    heappush(queue, (d + 1, neighbor))
    print("Region needs", instrs)
    regions_instrs *= instrs

print("Total", regions_instrs)
