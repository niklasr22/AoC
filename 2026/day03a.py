from pathlib import Path

data = Path("2026/inputs/day03.txt").read_text().strip()

grid = [[p == "#" for p in l] for l in data.splitlines()]

squares = 0
for y, line in enumerate(grid):
    for x, t in enumerate(line):
        if not t:
            continue
        # assume t is the upper left of potential squares
        for o, n in enumerate(grid[y][x + 1 :]):
            if not n:
                continue
            # n is upper right corner
            side = o + 1
            if (
                y + side < len(grid)
                and x + side < len(grid[0])
                and grid[y + side][x]
                and grid[y + side][x + side]
            ):
                squares += 1


print(squares)
