import sys

# Эталон: Флойд–Уоршелл по всем парам перекрёстков, затем минимум по всем парам абонентов.
# Двое идут навстречу по 10 км/ч, сближаются на 20 км/ч: dist км проходят за dist * 3 минуты.
data = list(map(int, sys.stdin.read().split()))
n, k, l = data[:3]
pos = data[3:3 + n]
e = data[3 + n:]
INF = float("inf")
d = [[0 if i == j else INF for j in range(k + 1)] for i in range(k + 1)]
for i in range(0, 3 * l, 3):
    u, v, w = e[i:i + 3]
    d[u][v] = d[v][u] = min(d[u][v], w)
for m in range(1, k + 1):
    for i in range(1, k + 1):
        for j in range(1, k + 1):
            d[i][j] = min(d[i][j], d[i][m] + d[m][j])
print(3 * min(d[pos[i]][pos[j]] for i in range(n) for j in range(i + 1, n)))
