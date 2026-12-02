from collections import Counter
from functools import reduce
from pathlib import Path

data: list[str] = Path("2026/inputs/day01.txt").read_text().strip().splitlines()

counter = Counter(data)

sorted_ids = sorted(list(counter.items()), key=lambda v: v[1])
three_least_common = list(map(lambda x: int(x[0]), sorted_ids[:3]))
print(reduce(lambda a, b: a * b, three_least_common))
