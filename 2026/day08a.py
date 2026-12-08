from pathlib import Path

seed, pw_start, pw_length, *_ = [
    line.split(": ")[1]
    for line in Path("2026/inputs/day08.txt").read_text().strip().splitlines()
]
pw_start = int(pw_start)
pw_length = int(pw_length)


def step(input: str, i: int) -> str:
    return input + input[i : i + i + 1][::-1]


def extract(input: str) -> str:
    return input[pw_start - 1 : pw_start - 1 + pw_length]


def is_long_enough(input: str) -> bool:
    return len(input) >= pw_start + pw_length - 1


string = seed
steps = 0
while not is_long_enough(string):
    string = step(string, steps)
    steps += 1
    print(string, steps)

print(extract(string))
