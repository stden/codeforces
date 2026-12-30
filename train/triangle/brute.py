import sys
from itertools import combinations

# Эталон: перебираем все тройки вершин и берём наибольшую площадь. O(n³).
data = sys.stdin.read().split()
n = int(data[0])
p = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]
best = 0
for a, b, c in combinations(p, 3):
    s = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    best = max(best, s)
print(best / 2)
