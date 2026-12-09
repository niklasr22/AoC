from pathlib import Path

text = Path("2026/inputs/day09.txt").read_text().strip()

grid = [list(l) for l in text.splitlines()]
single_loop_length = sum(len(row) - row.count("#") for row in grid)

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

moves = {
    "-": [(0, 1), (0, -1)],
    "|": [(1, 0), (-1, 0)],
    "J": [(-1, 0), (0, -1)],
    "L": [(-1, 0), (0, 1)],
    "7": [(1, 0), (0, -1)],
    "F": [(1, 0), (0, 1)],
}


def grid_print(grid, points: list = ()):
    cols = ["[31m", "[32m", "[33m", "[34m"]
    for cy, row in enumerate(grid):
        print(
            "".join(
                [
                    f"\033{cols.pop(0)}{cc}\033[0m" if (cy, cx) in points else cc
                    for cx, cc in enumerate(row)
                ]
            )
        )
    print()


while check:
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
        continue

    grid[y][x] = new
    free_neighbors = [(ny, nx) for (_, ny, nx) in n if grid[ny][nx] == "."]
    check.update(free_neighbors)


def find_loop(start, grid):
    loop = set()
    pos = start
    prev = None
    while pos not in loop:
        if grid[pos[0]][pos[1]] == ".":
            return set()  # hit open spot, no loop
        loop.add(pos)
        pos, prev = [
            (pos[0] + my, pos[1] + mx)
            for my, mx in moves[grid[pos[0]][pos[1]]]
            if prev is None or not (pos[0] + my == prev[0] and pos[1] + mx == prev[1])
        ][0], pos
    return loop


def valid_guesses(y, x, grid) -> set[str]:
    n = neighbors(y, x, grid)
    nc = list(map(lambda neigbor: neigbor[0], n))
    valid = set(moves.keys())
    if nc[L] != "." and nc[L] not in RC:
        valid.difference_update(LC)
    if nc[T] != "." and nc[T] not in BC:
        valid.difference_update(TC)
    if nc[R] != "." and nc[R] not in LC:
        valid.difference_update(RC)
    if nc[B] != "." and nc[B] not in TC:
        valid.difference_update(BC)
    if nc[L] in RC:
        valid.intersection_update(LC)
    if nc[T] in BC:
        valid.intersection_update(TC)
    if nc[R] in LC:
        valid.intersection_update(RC)
    if nc[B] in TC:
        valid.intersection_update(BC)
    return valid


candidates = True
while candidates:
    if type(candidates) != dict:
        candidates: dict[tuple, set] = {}

    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c != ".":
                continue
            candidates[(y, x)] = valid_guesses(y, x, grid)

    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c != ".":
                continue

            n = neighbors(y, x, grid)

            nc = list(map(lambda neigbor: neigbor[0], n))
            connections = (nc[L] in RC, nc[T] in BC, nc[R] in LC, nc[B] in TC)
            if sum(connections) != 1:
                # c has too few neighbors
                continue

            for ni, (nc, ny, nx) in enumerate(n):
                if nc != ".":
                    continue

                # check if connecting those two would form a short loop

                c_con = tuple(
                    True if ni == i else oc for i, oc in enumerate(connections)
                )

                grid[y][x] = solution.get(c_con)

                nn = neighbors(ny, nx, grid)
                nc = list(map(lambda neigbor: neigbor[0], nn))
                n_con = (nc[L] in RC, nc[T] in BC, nc[R] in LC, nc[B] in TC)
                if sum(n_con) != 2:
                    grid[y][x] = "."
                    # ni has no other defining neighbor
                    continue
                grid[ny][nx] = solution.get(n_con)
                loop = find_loop((y, x), grid)
                if loop and len(loop) != single_loop_length:
                    # c and nc form an illegal loop
                    candidates[(y, x)].difference_update(grid[y][x])
                    candidates[(ny, nx)].difference_update(grid[ny][nx])
                grid[ny][nx] = "."
                grid[y][x] = "."
            grid[y][x] = "."

    for (y, x), guesses in candidates.items():
        if len(guesses) == 1:
            grid[y][x] = guesses.pop()

    candidates = {k: v for k, v in candidates.items() if len(v) > 0}

print(calc_cost(grid))
