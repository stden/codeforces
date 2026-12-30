import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n, k до 8; числа до 10 или до 10^9. Половину запросов берём из
# последовательности, чтобы ответы YES и NO встречались и среди больших чисел.
n, k = rng.randint(1, 8), rng.randint(1, 8)
top = rng.choice([10, 10 ** 9])
a = [rng.randint(1, top) for _ in range(n)]
b = [rng.choice(a) if rng.randint(0, 1) else rng.randint(1, top) for _ in range(k)]
print(n, k)
print(*a)
print(*b)
