# Эталон: Дейкстра по состояниям «маска ходоков на том берегу, берег фонаря». Ход — любая непустая
# группа не больше c ходоков с берега, где фонарь, переходит на другой берег за время самого
# медленного из группы (обратно тоже можно идти группой). Для маленьких n.
import heapq
import sys

d = list(map(int, sys.stdin.read().split()))
n, c, t = d[0], d[1], d[2:]
full = (1 << n) - 1
slow = [max([t[i] for i in range(n) if m >> i & 1] or [0]) for m in range(1 << n)]
dist = {(0, 0): 0}
pq = [(0, 0, 0)]  # (время, маска на том берегу, берег фонаря: 0 — этот, 1 — тот)
while pq:
    w, m, s = heapq.heappop(pq)
    if m == full:
        print(w)
        break
    if w > dist[m, s]:
        continue
    here = full ^ m if s == 0 else m
    g = here
    while g:  # все непустые подмножества ходоков рядом с фонарём
        if bin(g).count("1") <= c:
            st, nw = (m ^ g, 1 - s), w + slow[g]
            if nw < dist.get(st, nw + 1):
                dist[st] = nw
                heapq.heappush(pq, (nw, *st))
        g = (g - 1) & here
