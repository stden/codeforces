import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: до 10 строк «N B», 2 <= B <= 36, N до 10^18 со случайной верхней
# границей. N = 0 тоже бывает: в условии N >= 1, но 0 есть в примере и в тестах.
for _ in range(rng.randint(1, 10)):
    print(rng.randint(0, rng.choice([3, 300, 10 ** 18])), rng.randint(2, 36))
