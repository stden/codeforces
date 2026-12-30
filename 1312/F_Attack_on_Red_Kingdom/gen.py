import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один вход: t наборов, n <= 3, a_i <= 6 — brute.py перебирает быстро.
t = rng.randint(1, 3)
print(t)
for _ in range(t):
    n = rng.randint(1, 3)
    print(n, *[rng.randint(1, 5) for _ in range(3)])
    print(*[rng.randint(0, 6) for _ in range(n)])
