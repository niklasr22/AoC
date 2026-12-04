import math
from pathlib import Path

codes = Path("2026/inputs/day04.txt").read_text().strip().splitlines()

# codes = [
#     "rgbrgbrgbr",
#     "?rv",
#     "o??v???y",
#     "??bg?v??",
#     "??b?????",
#     "???",
# ]


def fits(code: str, instr: str) -> bool:
    for cc, ic in zip(code, instr):
        if cc == "?":
            continue
        if ic != cc:
            return False
    return True


def one_fits(code: str, instrs: list[str]) -> bool:
    for instr in instrs:
        printed = instr * math.ceil(len(code) / len(instr))
        if fits(code, printed):
            return True
    return False


def min_cost(code: str) -> int:
    instr = code[0]
    instr_l = len(instr)

    if len(code.strip("?")) == 0:
        return 1

    chars = ["r", "g", "b", "y", "o", "v"]

    check_instrs = [instr]
    if instr == "?":
        check_instrs = chars

    while not one_fits(code, check_instrs):
        instr_l += 1
        if instr_l > len(code):
            print("RIP")
            exit(-1)
            break

        if code[instr_l - 1] != "?":
            check_instrs = [instr + code[instr_l - 1] for instr in check_instrs]
            continue

        check_instrs = [instr + c for c in chars for instr in check_instrs]

    return instr_l


costs = []
for code in codes:
    costs.append(min_cost(code))

print(sum(costs))
