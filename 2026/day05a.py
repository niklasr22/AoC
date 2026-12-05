import itertools
from pathlib import Path

buttons = Path("2026/inputs/day05.txt").read_text().strip().split(" ")

numbers = set()


def process(number: str, op: str) -> str:
    no = int(number)
    if op == "[oct]":
        return oct(no)[2:]
    if op == "[bksp]":
        return number[:-1] or "0"
    if op[:2] == "[*":
        return str(no * int(op[2]))
    if op[:2] == "[/":
        return str(no // int(op[2]))
    if op[2] == "]":
        return number + op[1]
    return number.replace(op[1], op[4])


for comb in itertools.combinations_with_replacement(buttons, 3):
    for i in itertools.permutations(comb, len(comb)):
        res = process("0", i[0])
        res = process(res, i[1])
        res = process(res, i[2])
        numbers.add(int(res))


print(sum(n for n in numbers))
