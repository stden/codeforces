import random
import sys

rng = random.Random(int(sys.argv[1]))
# Маленькие значения, чтобы пары (user, category) и времена часто совпадали.
# Тройки (user_id, category_id, create_time) в interests_log разные, как в условии.
n, m = rng.randint(1, 8), rng.randint(1, 8)
keys = rng.sample([(u, c, t) for u in range(1, 4) for c in range(1, 4) for t in range(1, 11)], n)
print(n, m)
for u, c, t in keys:
    print(u, c, t, rng.randint(1, 5))
for _ in range(m):
    print(rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 10), rng.randint(1, 11), rng.randint(0, 1))
