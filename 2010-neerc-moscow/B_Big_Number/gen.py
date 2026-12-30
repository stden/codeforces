import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: n от 2 до 7, k от 1 до n-1, числа от 1 до 50 (разной длины).
n = rng.randint(2, 7)
k = rng.randint(1, n - 1)
print(n, k)
print(*[rng.randint(1, 50) for _ in range(n)])
