import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест: t наборов (n, m) с 3 <= m < n <= 12, чтобы brute.py перебирал быстро.
t = rng.randint(1, 5)
print(t)
for _ in range(t):
    n = rng.randint(4, 12)
    m = rng.randint(3, n - 1)
    print(n, m)
