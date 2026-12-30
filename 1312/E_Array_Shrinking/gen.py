import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест: n <= 7, a_i от 1 до 3, чтобы слияния встречались часто, а brute.py работал быстро.
n = rng.randint(1, 7)
print(n)
print(*[rng.randint(1, 3) for _ in range(n)])
