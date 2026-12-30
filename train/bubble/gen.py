import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n <= 10 чисел от 1 до hi; маленький hi даёт много равных чисел.
n = rng.randint(1, 10)
hi = rng.choice([3, 10, 10 ** 9])
print(n)
print(*[rng.randint(1, hi) for _ in range(n)])
