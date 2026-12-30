import random
import sys
from itertools import combinations, permutations

rng = random.Random(int(sys.argv[1]))
# До 7 вершин. Граф — случайный с небольшим числом рёбер или кактус: к готовой части приклеиваются
# циклы и висячие пути, иногда плюс одно лишнее ребро (получается тета-граф). Типы различные или
# с повторами. e — перемешанные b или результат нескольких настоящих ходов, иногда с обменом двух.
n = max(rng.randint(1, 7), rng.randint(1, 7))
pairs = list(combinations(range(n), 2))
if rng.random() < 0.3:
    E = rng.sample(pairs, rng.randint(0, min(len(pairs), n + 2)))
else:
    E, k = [], 1
    while k < n:
        ln, v = min(n - k, rng.choice([1, 2, 2, 2, 3, 4])), rng.randrange(k)
        path = [v] + list(range(k, k + ln))
        E += zip(path, path[1:])
        if ln >= 2 and rng.random() < 0.9:
            E.append((v, k + ln - 1))
        k += ln
    rest = [p for p in pairs if p not in E]
    if rest and rng.random() < 0.3:
        E.append(rng.choice(rest))
pool = rng.sample(range(1, 10 ** 6 + 1), n)
b = pool if rng.random() < 0.5 else [rng.choice(pool[:rng.randint(1, n)]) for _ in range(n)]
e = b[:]
if rng.random() < 0.3:
    rng.shuffle(e)
else:
    adj = set(E) | {(y, x) for x, y in E}
    moves = [s for s in permutations(range(n))
             if all(s[v] == v or (v, s[v]) in adj and s[s[v]] != v for v in range(n))]
    for _ in range(rng.randint(1, 3)):
        s = rng.choice(moves)
        c = e[:]
        for v in range(n):
            c[s[v]] = e[v]
        e = c
    if rng.random() < 0.4:
        i, j = rng.randrange(n), rng.randrange(n)
        e[i], e[j] = e[j], e[i]
print(n, len(E))
for x, y in zip(b, e):
    print(x, y)
for x, y in E:
    print(x + 1, y + 1)
