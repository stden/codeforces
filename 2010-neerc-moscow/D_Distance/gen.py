import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: до 8 перекрёстков и 8 дорожек, бывают несвязные графы и кратные рёбра.
# Повторяем, пока хотя бы двое абонентов не окажутся в одной компоненте.
while True:
    k, l = rng.randint(2, 8), rng.randint(1, 8)
    n = rng.randint(2, min(k, 5))
    pos = rng.sample(range(1, k + 1), n)
    if rng.random() < 0.2:  # иногда двое стоят на одном перекрёстке
        pos[0] = pos[1]
    edges = [(*rng.sample(range(1, k + 1), 2), rng.randint(1, 10)) for _ in range(l)]
    comp = list(range(k + 1))  # метка компоненты — наименьший номер перекрёстка в ней
    for _ in range(k):
        for u, v, _w in edges:
            comp[u] = comp[v] = min(comp[u], comp[v])
    if len({comp[s] for s in pos}) < n:
        break
print(n, k, l)
print(*pos, sep="\n")
for edge in edges:
    print(*edge)
