import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: начальная цифра 0..9 и 1 <= N <= 30 (даже N = 30 brute.py считает быстро).
print(rng.randint(0, 9))
print(rng.randint(1, 30))
