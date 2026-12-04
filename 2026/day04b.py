import math
import sys
from pathlib import Path

sys.setrecursionlimit(10000)

codes = Path("2026/inputs/day04.txt").read_text().strip().splitlines()

code = "".join(codes)


def fits(code: str, instr: str) -> int:
    expanded_instr = instr * math.ceil(len(code) / len(instr))
    for cc, ic in zip(code, expanded_instr):
        if cc == "?" or ic == cc or ic == "?":
            continue
        return False
    return True


chars = ["r", "g", "b", "y", "o", "v"]


def search(code: str, instr: str) -> bool:
    var = instr.find("?")
    if var == -1:
        return fits(code, instr)

    for c in chars:
        new_instr = instr[:var] + c + instr[var + 1 :]
        if fits(code, new_instr) and search(code, new_instr):
            return True
    return False


def reduce_vars(code: str, instr: str) -> tuple[bool, str]:
    instr_decomp = list(instr)
    for i in range(1, math.ceil(len(code) / len(instr))):
        code_patch = code[len(instr) * (i - 1) : len(instr) * (i)]
        for i, (cc, ci) in enumerate(zip(code_patch, instr_decomp)):
            if ci != "?" and cc != "?" and ci != cc:
                return False, ""

            if ci == "?" and cc != "?":
                instr_decomp[i] = cc
                break
    return True, "".join(instr_decomp)


for l in range(1, len(code)):
    instr = code[:l]

    worth_exploring, instr = reduce_vars(code, instr)
    if not worth_exploring:
        continue

    if search(code, instr):
        print(l)
        exit(0)

print("RIP")
