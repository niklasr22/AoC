from pathlib import Path

program = Path("2026/test/day11.txt").read_text().strip().splitlines()

acc = 412
for line in program:
    splits: list[str] = line.split(" if acc ")
    if len(splits) == 2:
        param = int(splits[1][2:])
        comp = splits[1][0]
        if (comp == "<" and acc >= param) or (comp == ">" and acc <= param):
            continue

    if splits[0].startswith("acc = acc + "):
        acc += int(splits[0][12:])
    else:
        acc = int(splits[0][6 : splits[0].find(" - ")]) - acc
print(acc)
