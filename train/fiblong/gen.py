import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n от 0 до 25, чтобы рекурсивный brute.py считал быстро.
print(rng.randint(0, 25))
