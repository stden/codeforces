import random
import sys

rng = random.Random(int(sys.argv[1]))
# n от 2 до 8, c от 2 до n + 1 (бывает и c ≥ n). Времена: мелкие с повторами, несколько быстрых
# и много медленных или любые до 10^9.
n = rng.randint(2, 8)
c = rng.randint(2, n + 1)
kind = rng.randrange(3)
if kind == 0:
    t = [rng.randint(1, 5) for _ in range(n)]
elif kind == 1:
    k = rng.randint(1, min(c, n))
    t = [rng.randint(1, 3) for _ in range(k)] + [rng.randint(20, 40) for _ in range(n - k)]
else:
    t = [rng.randint(1, 10**9) for _ in range(n)]
rng.shuffle(t)
print(n, c)
print(*t)
