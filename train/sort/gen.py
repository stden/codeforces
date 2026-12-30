import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n <= 10 чисел от 1 до 3 (много повторов) или от 1 до 1000.
n = rng.randint(1, 10)
hi = rng.choice((3, 1000))
print(n)
print(*[rng.randint(1, hi) for _ in range(n)])
