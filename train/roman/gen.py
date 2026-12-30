import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: T <= 5 чисел, каждое до 10, до 100 или до 3000, чтобы попадали все разряды.
t = rng.randint(1, 5)
print(t)
for _ in range(t):
    print(rng.randint(1, rng.choice((10, 100, 3000))))
