import random
import sys
from collections import Counter

rng = random.Random(int(sys.argv[1]))
# Случайные рычаги, затем все 2^n конфигураций от начала AA…A (все пирамиды ankh вверх). В половине тестов маленький
# тест для brute.py (n ≤ 5, k ≤ 2), иначе n ≤ 12, k ≤ 5. Рычаги берутся из небольшого запаса векторов
# со случайным знаком и с перевесом нулей, чтобы встречались повторы, пары ±v и нулевые рычаги.
if rng.random() < 0.5:
    n, k = rng.randint(1, 5), rng.randint(1, 2)
else:
    n, k = rng.randint(1, 12), rng.randint(1, 5)
pool = [[rng.choice((0, 0, 1, 2)) for _ in range(k)] for _ in range(rng.randint(1, n))]
cfg = [[0] * k]
for _ in range(n):
    v, sg = rng.choice(pool), rng.choice((1, 2))
    cfg += [[(a + sg * b) % 3 for a, b in zip(c, v)] for c in cfg]
cnt = Counter("".join("AEI"[a] for a in c) for c in cfg)
print(n, k, len(cnt))
for c, f in cnt.items():
    print(c, f)
