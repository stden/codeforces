import random
import sys

# Тест на максимальное время: T = 1000, n = 30, k = 2, a_i близки к 10^16 (больше всего разрядов).
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
T = 1000
print(T)
for _ in range(T):
    print(30, 2)
    print(*[rng.randint(10**16 - 10**6, 10**16) for _ in range(30)])
