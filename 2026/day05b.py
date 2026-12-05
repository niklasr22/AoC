from pathlib import Path

buttons = Path("2026/inputs/day05.txt").read_text().strip().split(" ")


def process(number: str, op: str) -> str:
    no = int(number)
    res = ""
    if op == "[oct]":
        res = oct(no)[2:]
    elif op == "[bksp]":
        res = number[:-1] or "0"
    elif op[:2] == "[*":
        res = str(no * int(op[2]))
    elif op[:2] == "[/":
        res = str(no // int(op[2]))
    elif op[2] == "]":
        res = number + op[1]
    else:
        res = number.replace(op[1], op[4])
    if len(res) > 4:
        return number
    return res.lstrip("0") or "0"


numbers = set()
to_check = {"0"}
while to_check:
    new_numbers = set()
    numbers.update(to_check)
    for n in to_check:
        for b in buttons:
            display = process(n, b)
            if display not in numbers:
                new_numbers.add(display)
    to_check = new_numbers

print(sum(int(n) for n in numbers))
