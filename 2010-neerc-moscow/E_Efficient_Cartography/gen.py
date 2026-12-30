import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: M, N <= 8, A, B <= 5 — brute.py считает быстро.
# Концы строк L и R — независимые случайные блуждания; область берём, только если она допустима:
# L <= R в каждой строке, соседние строки пересекаются или касаются углом (связность,
# годятся оба её толкования) и каждый столбец задет подряд идущими строками.
m, n = rng.randint(1, 8), rng.randint(1, 8)


def ok(rows):
    if any(l > r for l, r in rows):
        return False
    if any(max(l1, l2) > min(r1, r2) + 1 for (l1, r1), (l2, r2) in zip(rows, rows[1:])):
        return False
    for c in range(1, n + 1):
        hit = [i for i, (l, r) in enumerate(rows) if l <= c <= r]
        if hit and hit[-1] - hit[0] + 1 != len(hit):
            return False
    return True


while True:
    l, r = rng.randint(1, n), rng.randint(1, n)
    rows = []
    for _ in range(m):
        rows.append((l, r))
        l = min(max(l + rng.randint(-2, 2), 1), n)
        r = min(max(r + rng.randint(-2, 2), 1), n)
    if ok(rows):
        break
print(m, n, rng.randint(1, 5), rng.randint(1, 5))
for l, r in rows:
    print(l, r)
