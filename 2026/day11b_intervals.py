from pathlib import Path

program = Path("2026/inputs/day11.txt").read_text().strip().splitlines()


def unify_intervals(intervals: set) -> set:
    sorted_ints = list(sorted(intervals))

    i = 0
    while i < len(sorted_ints) - 1:
        lo, hi = sorted_ints[i]
        nlo, nhi = sorted_ints[i + 1]
        if nlo - 1 <= hi:
            sorted_ints[i + 1] = (lo, max(nhi, hi))
            sorted_ints.pop(i)
        else:
            i += 1

    return set(sorted_ints)


def run_for(program, accs):
    for i, line in enumerate(program[::-1]):
        new_accs = set()
        splits: list[str] = line.split(" if acc ")

        imm, op = None, None
        if splits[0].startswith("acc = acc + "):
            imm = int(splits[0][12:])
            op = "+"
        else:
            imm = int(splits[0][6 : splits[0].find(" - ")])
            op = "-"

        param, comp = None, None
        if len(splits) == 2:
            param = int(splits[1][2:])
            comp = splits[1][0]

        if not comp:
            for lo, hi in accs:
                b_lo = lo - imm if op == "+" else imm - hi
                b_hi = hi - imm if op == "+" else imm - lo
                new_accs.add((b_lo, b_hi))
            accs = unify_intervals(new_accs)
            continue

        ints = []
        for lo, hi in accs:
            if lo < param < hi:
                ints.append((lo, param - 1 if comp == "<" else param))
                ints.append((param if comp == "<" else param + 1, hi))
            else:
                ints.append((lo, hi))

        for lo, hi in ints:
            if (comp == "<" and param <= lo) or (comp == ">" and hi <= param):
                new_accs.add((lo, hi))

            b_lo = lo - imm if op == "+" else imm - hi
            b_hi = hi - imm if op == "+" else imm - lo

            if comp == "<":
                if b_lo < param <= b_hi:
                    b_hi = param - 1
                elif param <= b_lo:
                    continue

            if comp == ">":
                if b_lo <= param <= b_hi:
                    b_lo = param
                elif b_hi <= param:
                    continue

            new_accs.add((b_lo, b_hi))

        accs = unify_intervals(new_accs)

    print(sum(hi - lo + 1 for lo, hi in accs))
    return accs


run_for(program, [(2026, 2026)])
