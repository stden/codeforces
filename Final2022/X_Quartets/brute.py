import sys
from itertools import product

# Эталон по определению. Каждое правило касается карт одного набора, а наборы связывает только
# раздача по 8 карт. Поэтому для каждого набора перебираем все 4^4 начальных владельцев его карт,
# прямо симулируем действия с этим набором и запоминаем номер первого нарушения (INF, если его нет):
# отдающий держит карту, выкладывающий квартет держит все 4 карты, просящий держит карту набора,
# ответивший «нет» не держит карту. Затем по наборам перебираем, сколько карт набора у каждого
# игрока, и среди раздач 8/8/8/8 берём наибольший момент первого нарушения: это первое действие,
# после которого не осталось ни одной честной раздачи.
lines = sys.stdin.read().split("\n")
n = int(lines[0])
acts = [l.split() for l in lines[1:n + 1]]
INF = n + 1
dp = {(0, 0, 0, 0): INF}  # сколько карт у игроков -> лучший момент первого нарушения
for s in "12345678":
    ev = [(i, a) for i, a in enumerate(acts, 1) if (a[2] if a[1] == "Q" else a[3][0]) == s]
    best = {}
    for own in product(range(4), repeat=4):
        pos, fail = list(own), INF
        for i, a in ev:
            x = int(a[0]) - 1
            if a[1] == "Q":
                good = pos == [x] * 4
                pos = [-1] * 4
            else:
                y, k, yes = int(a[2]) - 1, "ABCD".index(a[3][1]), a[4] == "yes"
                good = x in pos and (pos[k] == y) == yes
                if yes:
                    pos[k] = x
            if not good:
                fail = i
                break
        cnt = tuple(own.count(p) for p in range(4))
        best[cnt] = max(best.get(cnt, 0), fail)
    nxt = {}
    for u, f in dp.items():
        for v, g in best.items():
            w = tuple(a + b for a, b in zip(u, v))
            if max(w) <= 8:
                nxt[w] = max(nxt.get(w, 0), min(f, g))
    dp = nxt
ans = dp[(8, 8, 8, 8)]
print("yes" if ans == INF else f"no\n{ans}")
