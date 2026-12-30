import sys

LIM = 600
cache = {}


def table(x, y, z):
    # G[a][s] — число Гранди замка с a защитниками и последней атакой типа s.
    if (x, y, z) in cache:
        return cache[(x, y, z)]
    d = (0, x, y, z)
    G = [[0] * 4 for _ in range(LIM + 1)]
    for a in range(1, LIM + 1):
        for s in range(4):
            opts = {G[max(0, a - d[T])][T] for T in (1, 2, 3) if not (T == s and T != 1)}
            m = 0
            while m in opts:
                m += 1
            G[a][s] = m
    # Период (с некоторого места G повторяется с шагом p).
    p = 1
    while not all(G[a] == G[a + p] for a in range(LIM // 2, LIM + 1 - p)):
        p += 1
    s0 = LIM // 2
    while s0 > 0 and G[s0 - 1] == G[s0 - 1 + p]:
        s0 -= 1
    cache[(x, y, z)] = (G, s0, p)
    return cache[(x, y, z)]


def grundy(v, s, G, s0, p):
    if v > LIM:
        v = s0 + (v - s0) % p
    return G[v][s]


data = sys.stdin.read().split()
t = int(data[0])
pos = 1
out = []
for _ in range(t):
    n, x, y, z = map(int, data[pos:pos + 4])
    pos += 4
    a = list(map(int, data[pos:pos + n]))
    pos += n
    G, s0, p = table(x, y, z)
    X = 0
    for v in a:
        X ^= grundy(v, 0, G, s0, p)
    cnt = 0
    for v in a:
        if v == 0:
            continue
        target = X ^ grundy(v, 0, G, s0, p)
        for T, dv in ((1, x), (2, y), (3, z)):
            if grundy(max(0, v - dv), T, G, s0, p) == target:
                cnt += 1
    out.append(str(cnt))
print("\n".join(out))
