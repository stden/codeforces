import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: 1 <= N <= 6, чтобы brute.py перебирал N! путей быстро.
# Числа то из всего диапазона 0..1000, то маленькие (много равных сумм).
n = rng.randint(1, 6)
hi = rng.choice([3, 1000])
print(n)
for _ in range(1 << n):
    print(rng.randint(0, hi))
