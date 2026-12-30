import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест: t наборов, в каждом n <= 6 и a_i <= 10 — brute.py перебирает перестановки быстро.
t = rng.randint(1, 5)
print(t)
for _ in range(t):
    n = rng.randint(1, 6)
    print(n)
    print(*[rng.randint(1, 10) for _ in range(n)])
