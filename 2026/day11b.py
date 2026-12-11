from pathlib import Path

program = Path("2026/test/day11.txt").read_text().strip().splitlines()
# program = ["acc = acc + 10 if acc < 100"]

accs = {2026}
for i, line in enumerate(program[::-1]):
    new_accs = set()
    print(i, "/", len(program), len(accs))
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
        print(line)

    for acc in accs:
        b_acc = acc - imm if op == "+" else imm - acc

        if comp:
            if (comp == "<" and b_acc < param) or (comp == ">" and b_acc > param):
                new_accs.add(b_acc)
            if (comp == "<" and acc >= param) or (comp == ">" and acc <= param):
                new_accs.add(acc)
        else:
            new_accs.add(b_acc)
    accs = new_accs
    print(sorted(accs))
print(len(accs))


# acc = acc + 10 if acc < 100
# acc = 200


# b_acc = 190, aber b_acc !< 100


# acc = acc + 10 if acc < 100
# acc = 105
# b_acc = 105 ok, weil b_acc !< 100
# b_acc = 95, und b_acc < 100, also ok
# => interval = []

# acc = acc + 10 if acc < 100
# acc = 95
# b_acc = acc = 95 not ok, weil b_acc < 100
# b_acc = 85, und b_acc < 100, also ok
