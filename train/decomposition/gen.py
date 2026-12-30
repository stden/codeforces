import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: N от 1 до 12, чтобы brute.py перебрал 2^(N-1) расстановок «+» быстро.
print(rng.randint(1, 12))
