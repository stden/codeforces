import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест: 2 <= n <= m <= 6, чтобы brute.py перебирал быстро.
m = rng.randint(2, 6)
n = rng.randint(2, m)
print(n, m)
