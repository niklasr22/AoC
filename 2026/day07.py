from pathlib import Path

import z3

data = [
    tuple(loc.split(" ", maxsplit=1))
    for loc in Path("2026/inputs/day07.txt").read_text().strip().splitlines()
]

s = z3.Solver()


points = dict()

for loc, descr in data:
    if not loc in points:
        points[loc] = z3.RealVector(loc, 2)

    if descr.startswith("is at"):
        coord = tuple(map(int, descr.rsplit(" ", 1)[-1].split(",")))
        s.assert_and_track(points[loc][0] == coord[0], loc + " " + descr + " 1")
        s.assert_and_track(points[loc][1] == coord[1], loc + " " + descr + " 2")
        continue

    descr_splits = descr.rsplit(" ", 4)
    if descr.startswith("is between"):
        dep1 = descr_splits[-3]
        dep2 = descr_splits[-1]

        if not dep1 in points:
            points[dep1] = z3.RealVector(dep1, 2)

        if not dep2 in points:
            points[dep2] = z3.RealVector(dep2, 2)

        s.assert_and_track(
            2 * points[loc][0] == points[dep1][0] + points[dep2][0],
            loc + " " + descr + " 1",
        )
        s.assert_and_track(
            2 * points[loc][1] == points[dep1][1] + points[dep2][1],
            loc + " " + descr + " 2",
        )
    else:
        dep = descr_splits[-1]
        if not dep in points:
            points[dep] = z3.RealVector(dep, 2)
        offset = tuple(map(int, descr_splits[1].split(",")))

        s.assert_and_track(
            points[loc][0] == points[dep][0] + offset[0],
            loc + " " + descr + " 1",
        )
        s.assert_and_track(
            points[loc][1] == points[dep][1] + offset[1],
            loc + " " + descr + " 2",
        )

if s.check() == z3.unsat:
    print("Shit")
    print(s.unsat_core())
    exit()


m = s.model()
print("a", str(m[points["SHOVEL"][0]]) + "," + str(m[points["SHOVEL"][1]]))
print("b", str(m[points["X"][0]]) + "," + str(m[points["X"][1]]))
