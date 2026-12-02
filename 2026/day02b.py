from pathlib import Path

program: str = Path("2026/inputs/day02.txt").read_text().strip()

pattern = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}

program = list(sorted(program, key=lambda x: order[x]))

pos = 0
dist = 0
last = "r"
for c in program:
    move = (
        (pattern[c] - pattern[last])
        if pattern[c] > pattern[last]
        else (6 - pattern[last] + pattern[c])
    )
    pos = pos + move
    last = c

print(pos)
