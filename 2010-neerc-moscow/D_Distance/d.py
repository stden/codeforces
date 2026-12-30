import sys
from heapq import heapify, heappop, heappush

# Двое идут навстречу по 10 км/ч: пара на расстоянии dist км встретится через dist / 20 ч = dist * 3 мин.
# Дейкстра сразу от всех абонентов: dist[v] — путь до ближайшего, src[v] — его перекрёсток.
# Ребро (u, v) с src[u] != src[v] даёт путь между двумя абонентами длины dist[u] + w + dist[v],
# а на кратчайшем пути ближайшей пары такое ребро есть и сумма на нём не больше длины пути.
# Ответ — 3 * минимум этой суммы по таким рёбрам. O((K + L) log K).
nums = list(map(int, sys.stdin.buffer.read().split()))
n, k, l = nums[:3]
pos = nums[3:3 + n]
if len(set(pos)) < n:  # двое на одном перекрёстке встречаются сразу
    print(0)
    sys.exit()
e = nums[3 + n:3 + n + 3 * l]
edges = list(zip(e[::3], e[1::3], e[2::3]))
adj = [[] for _ in range(k + 1)]
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

INF = 10 ** 18
dist = [INF] * (k + 1)
src = [0] * (k + 1)  # 0 — перекрёсток недостижим
for s in pos:
    dist[s] = 0
    src[s] = s
heap = [(0, s) for s in pos]
heapify(heap)
while heap:
    d, u = heappop(heap)
    if d > dist[u]:
        continue
    for v, w in adj[u]:
        if d + w < dist[v]:
            dist[v] = d + w
            src[v] = src[u]
            heappush(heap, (d + w, v))
print(3 * min(dist[u] + w + dist[v] for u, v, w in edges if src[u] != src[v]))
