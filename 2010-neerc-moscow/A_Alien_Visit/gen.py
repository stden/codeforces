import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: n <= 4 кругов, r <= 3, центры от 0 до 8 — brute.py считает быстро.
n = rng.randint(1, 4)
r = rng.randint(1, 3)
print(n, r)
print(*[rng.randint(0, 8) for _ in range(n)])
