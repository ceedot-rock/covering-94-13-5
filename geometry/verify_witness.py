"""Run with Python 3 and NumPy. No search code or input designs required."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from math import comb
import numpy as np

data = Path(__file__).with_name("best.bin").read_bytes()
if sha256(data).hexdigest() != "f9255be9b113dab26cbbd9d7d5e383da498820abf1694e9c0a8f673215d34f51":
    raise ValueError("Unexpected witness digest")
rows = np.frombuffer(data, dtype=np.uint8).reshape(-1, 13)
if len(rows) != 108116 or len(set(map(bytes, rows))) != len(rows):
    raise ValueError("Incorrect number of distinct blocks")
if rows.min() < 1 or rows.max() > 94 or not np.all(rows[:, 1:] > rows[:, :-1]):
    raise ValueError("Invalid point labels")
seen = np.zeros(comb(94, 5), dtype=bool)
weights = np.array([[comb(n, j) for n in range(94)] for j in range(1, 6)], dtype=np.int32)
columns = np.array(list(combinations(range(13), 5))).T
for i in range(0, len(rows), 256):
    part = rows[i:i+256] - 1
    ranks = sum(weights[j, part[:, col]] for j, col in enumerate(columns))
    seen[ranks] = True
print(f"{len(rows):,} distinct blocks, {seen.sum():,} targets covered, {(~seen).sum():,} missing")
if not seen.all():
    raise ValueError("Incomplete covering")
