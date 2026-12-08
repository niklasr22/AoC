import math
from pathlib import Path

seed, pw_start, pw_length, *_ = [
    line.split(": ")[1]
    for line in Path("2026/inputs/day08.txt").read_text().strip().splitlines()
]
pw_start = int(pw_start) + 100000000000000
pw_length = int(pw_length)


def step(input: str, i: int) -> str:
    return input + input[i : i + i + 1][::-1]


def steps_for_length(length: int) -> float:
    summed_steps = length - len(seed)
    steps = (-1 + math.sqrt(1 + 8 * summed_steps)) / 2
    return steps


def length_for_steps(steps: int) -> int:
    return len(seed) + (steps * (steps + 1)) // 2


string = seed
steps = 0


pw_end = pw_start + pw_length

print("pw pos:", pw_start)
steps_for_full_pw = int(math.ceil(steps_for_length(pw_end)))
steps_for_pw_start = int(math.ceil(steps_for_length(pw_start)))

min_steps_for_copy_source = int(
    math.ceil(steps_for_length(steps_for_full_pw + steps_for_full_pw))
)

while steps < min_steps_for_copy_source:
    string = step(string, steps)
    steps += 1

# replicate string for pw end step and the previous step
contains_pw = (
    string[steps_for_full_pw - 2 : steps_for_full_pw + steps_for_full_pw - 3][::-1]
    + string[steps_for_full_pw - 1 : steps_for_full_pw + steps_for_full_pw - 1][::-1]
)

is_at = pw_start - length_for_steps(steps_for_full_pw - 2)
print(contains_pw[is_at - 1 : is_at + pw_length - 1])
