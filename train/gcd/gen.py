import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: a = g * x, b = g * y, чтобы НОД часто был больше 1; числа до 9000 — brute.py считает быстро.
g = rng.randint(1, rng.choice((1, 30)))
print(g * rng.randint(1, 300), g * rng.randint(1, 300))
