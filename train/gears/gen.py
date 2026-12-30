import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: 2 <= N <= 4 шестерёнок по 5..15 зубцов, чтобы brute.py считал быстро.
# Ответ существует всегда: b[k] — остатки случайного момента t0.
n = rng.randint(2, 4)
a = [rng.randint(5, 15) for _ in range(n)]
t0 = rng.randint(0, 10 ** 5)
print(n)
print(*a)
print(*[t0 % x for x in a])
