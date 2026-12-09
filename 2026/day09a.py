from pathlib import Path

text = Path("2026/test/day09.txt").read_text().strip()

grid = [list(l) for l in text.splitlines()]

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def calc_cost(g: list[list[str]]) -> int:
    cost = 0
    for y, row in enumerate(g):
        for x, c in enumerate(row):
            if c not in costs:
                continue
            cost += costs[c] * (1 + y + x * 1000)
    return cost


def neighbors(y, x, g) -> list[tuple[str, int, int]]:
    # returns char (l, t, r, b)
    return [
        (
            (g[y + oy][x + ox], y + oy, x + ox)
            if 0 <= y + oy < len(g) and 0 <= x + ox < len(g[0])
            else ("#", y, x)
        )
        for oy, ox in [(0, -1), (-1, 0), (0, 1), (1, 0)]
    ]


check = set()
for y, row in enumerate(grid):
    for x, c in enumerate(row):
        check.add((y, x))

L = 0
T = 1
R = 2
B = 3

BC = {"|", "F", "7"}
TC = {"|", "L", "J"}
LC = {"-", "7", "J"}
RC = {"-", "F", "L"}

S = {"#", "-", "|", "F", "J", "L", "7"}

# solution = {
#     "L": (None, BC, LC, None),
#     "7": (RC, None, None, TC),
#     "-": (RC, None, LC, None),
#     "|": (None, BC, None, TC),
#     "J": (RC, BC, None, None),
#     "F": (None, None, LC, TC),
# }


# Connection based
solution = {
    (False, True, True, False): "L",
    (True, False, False, True): "7",
    (True, False, True, False): "-",
    (False, True, False, True): "|",
    (True, True, False, False): "J",
    (False, False, True, True): "F",
}

block_solutions = {
    (True, True, False, False): "F",
    (False, True, True, False): "7",
    (False, False, True, True): "J",
    (True, False, False, True): "L",
}


print(check)
while check:
    print(len(check))
    y, x = check.pop()
    if grid[y][x] != ".":
        continue

    new = None
    n = neighbors(y, x, grid)
    nc = list(map(lambda neigbor: neigbor[0], n))

    blocks = (nc[L] == "#", nc[T] == "#", nc[R] == "#", nc[B] == "#")
    new = block_solutions.get(blocks)

    if new == None:
        connections = (nc[L] in RC, nc[T] in BC, nc[R] in LC, nc[B] in TC)
        new = solution.get(connections)

    if new == None:
        non_connections = (
            not nc[L] in S - RC,
            not nc[T] in S - BC,
            not nc[R] in S - LC,
            not nc[B] in S - TC,
        )
        new = solution.get(non_connections)

    if new == None:
        print("Skip because no solution", y, x)
        continue

    print("placed", y, x, c)

    grid[y][x] = new
    print(n)
    free_neighbors = [(ny, nx) for (_, ny, nx) in n if grid[ny][nx] == "."]
    print("recheck", free_neighbors)
    check.update(free_neighbors)

for row in grid:
    print("".join(row))

print(calc_cost(grid))
