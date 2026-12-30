import random
import sys

rng = random.Random(int(sys.argv[1]))
# n от 1 до 10 (перебор 2^n раскладок), порядок погрузки — случайная перестановка.
n = rng.randint(1, 10)
p = list(range(1, n + 1))
rng.shuffle(p)
print(n)
print(*p)
