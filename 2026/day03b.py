from pathlib import Path

data = Path("2026/inputs/day03.txt").read_text().strip()

grid = [[p == "#" for p in l] for l in data.splitlines()]

squares = 0
for y, line in enumerate(grid):
    for x, t in enumerate(line):
        if not t:
            continue
        # assume t is the "upper left" of potential squares
        # potential "lower" left corners have y2 in y-gridheight and x2 in 0-x
        for oy, ln in enumerate(grid[y + 1 :]):
            for x2, n in enumerate(grid[y + 1 + oy][: x + 1]):
                if not n:
                    continue
                # n is "lower left" corner
                sideY = oy + 1
                sideX = x - x2
                y2 = y + sideY
                if (
                    y2 + sideX < len(grid)
                    and x + sideY < len(grid[0])
                    and grid[y + sideX][x + sideY]
                    and grid[y2 + sideX][x2 + sideY]
                ):
                    squares += 1


print(squares)
