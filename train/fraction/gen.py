import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: 1 <= N <= 1000; иногда точный квадрат, иначе любое N.
if rng.random() < 0.2:
    print(rng.randint(1, 31) ** 2)
else:
    print(rng.randint(1, 1000))
