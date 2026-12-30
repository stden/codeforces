import heapq
import sys

# Эталон по определению: Дейкстра по строкам бора.
# Ход 1: приписать букву (стоит 1). Ход 2: взять j-ю строку из S с префиксом t (стоит j).
data = sys.stdin.read().split()
n = int(data[0])
s = [""] * (n + 1)
kids = [[] for _ in range(n + 1)]
pos = 1
for i in range(1, n + 1):
    p, c = int(data[pos]), data[pos + 1]
    pos += 2
    s[i] = s[p] + c
    kids[p].append(i)
k = int(data[pos])
pos += 1
a = [int(x) for x in data[pos:pos + k]]
S = sorted(s[x] for x in a)
node = {s[i]: i for i in range(n + 1)}

dist = {"": 0}
pq = [(0, "")]
while pq:
    d, t = heapq.heappop(pq)
    if dist[t] < d:
        continue
    for c in kids[node[t]]:
        if d + 1 < dist.get(s[c], 10**18):
            dist[s[c]] = d + 1
            heapq.heappush(pq, (d + 1, s[c]))
    for j, x in enumerate((x for x in S if x.startswith(t)), 1):
        if d + j < dist.get(x, 10**18):
            dist[x] = d + j
            heapq.heappush(pq, (d + j, x))
print(" ".join(str(dist[s[x]]) for x in a))
