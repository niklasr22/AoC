from collections import defaultdict
from functools import cache
from heapq import heappop, heappush
from pathlib import Path

data = Path("2026/inputs/day12.txt").read_text().strip().split("\n\n\n")


def parse_grid(txt: str):
    return [list(row) for row in txt.splitlines()]


rooms = {
    sec[6]: (parse_grid(sec.split("\n\n")[1]), parse_grid(sec.split("\n\n")[2]))
    for sec in data
}

mundane_side = len(rooms["T"][0])

entries = {
    "T": (0, mundane_side // 2),
    "B": (mundane_side - 1, mundane_side // 2),
    "L": (mundane_side // 2, 0),
    "R": (mundane_side // 2, mundane_side - 1),
}

trans = {
    "T": "B",
    "B": "T",
    "L": "R",
    "R": "L",
}


def mundane_bfs(grid, start, end):
    visited = set()
    dist = {start: 0}
    queue = [start]
    while queue:
        pos = queue.pop(0)
        if pos == end:
            return dist[pos]

        visited.add(pos)

        y, x = pos
        for oy, ox in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            ny = oy + y
            nx = ox + x
            if (
                0 <= ny < len(grid)
                and 0 <= nx < len(grid[0])
                and grid[ny][nx] != "#"
                and (ny, nx) not in visited
            ):
                dist[(ny, nx)] = dist.get(pos, 0) + 1
                queue.append((ny, nx))
    return None


@cache
def rec_room_rs(room_name, start=None, end=None, rec=0):
    if rec == 0:
        return mundane_bfs(rooms[room_name][1], entries[start], entries[end])

    room = rooms[room_name][0]

    dist = defaultdict(lambda: float("inf"))

    queue = (
        [(0, (y, 0), "L") for y in range(len(room))]
        if start is None
        else [(0, entries[start], start)]
    )

    targets = (
        {(y, len(room[0]) - 1) for y in range(len(room))}
        if end is None
        else {entries[end]}
    )

    for _, pos, side in queue:
        dist[(pos, side)] = 0

    while queue:
        d, pos, side = heappop(queue)

        y, x = pos

        if pos in targets:
            if side == end:
                return d
            inner_walk = rec_room_rs(room[y][x], side, end, rec - 1)
            if inner_walk is not None:
                return d + inner_walk

        for oy, ox, our_exit in [(0, 1, "R"), (0, -1, "L"), (1, 0, "B"), (-1, 0, "T")]:
            ny = oy + y
            nx = ox + x

            inner_walk = rec_room_rs(room[y][x], side, our_exit, rec - 1)
            if inner_walk is None:
                continue

            current_dist = d + inner_walk + 1

            if current_dist - 1 < dist[((y, x), our_exit)]:
                dist[((y, x), our_exit)] = current_dist - 1

            if (
                0 <= ny < len(room)
                and 0 <= nx < len(room[0])
                and current_dist < dist[((ny, nx), trans[our_exit])]
            ):
                dist[((ny, nx), trans[our_exit])] = current_dist
                heappush(queue, (current_dist, (ny, nx), trans[our_exit]))
    return None


def expand_grid(base, mode=0):
    new = [
        [None for _ in range(len(base) * mundane_side)]
        for _ in range(len(base) * mundane_side)
    ]
    for y, row in enumerate(base):
        for x, room in enumerate(row):
            for ry, room_row in enumerate(rooms[room][mode]):
                for rx, c in enumerate(room_row):
                    new[y * mundane_side + ry][x * mundane_side + rx] = c
    return new


print(rec_room_rs("T", "L", "R", rec=9))
