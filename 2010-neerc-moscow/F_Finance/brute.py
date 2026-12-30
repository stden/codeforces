import sys
from itertools import combinations

# Эталон: перебираем все C(52, 4) расписаний следующего года и считаем плату по определению.
# Недели нумеруем подряд: текущий год — 1..52, следующий — 53..104.
# Плата в 52-х долях: len · (число рабочих недель среди 52 недель перед началом части).
cur = list(map(int, sys.stdin.read().split()))
best = None
for nxt in combinations(range(53, 105), 4):
    vac = cur + list(nxt)
    cost = 0
    for a in nxt:
        if a - 1 in nxt:
            continue  # не начало части
        ln = 1
        while a + ln in nxt:
            ln += 1
        cost += ln * (52 - sum(a - 52 <= w < a for w in vac))
    if best is None or cost < best[0]:
        best = (cost, nxt)
print(*(w - 52 for w in best[1]))
