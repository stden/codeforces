import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест: T наборов, n <= 3, k от 2 до 4.
# Половина массивов собрана из случайных шагов (ответ YES), половина берётся случайно.
T = rng.randint(1, 4)
print(T)
for _ in range(T):
    n = rng.randint(1, 3)
    k = rng.randint(2, 4)
    print(n, k)
    if rng.random() < 0.5:
        v = [0] * n
        for i in range(rng.randint(0, 4)):
            c = rng.randint(0, n)
            if c:
                v[c - 1] += k ** i
        a = v
    else:
        a = [rng.randint(0, 20) for _ in range(n)]
    print(*a)
