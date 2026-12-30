import sys

# Дерево бора: f[v] — минимум секунд, чтобы получить строку v.
# Для строки v из S: f[v] = min(f[родитель] + 1, min по предкам u (f[u] - C(u) + [u in S]) + C(v)),
# где C(v) — число строк из S с предпорядковым номером не больше v (ранг v среди строк из S в поддереве).
data = sys.stdin.buffer.read().split()
n = int(data[0])
par = [0] * (n + 1)
ch = [0] * (n + 1)
kids = [[] for _ in range(n + 1)]
pos = 1
for i in range(1, n + 1):
    p = int(data[pos])
    par[i] = p
    ch[i] = data[pos + 1][0]
    kids[p].append(i)
    pos += 2
k = int(data[pos])
pos += 1
inS = bytearray(n + 1)
for x in data[pos:pos + k]:
    inS[int(x)] = 1
a = [int(x) for x in data[pos:pos + k]]

INF = 10**18
f = [0] * (n + 1)
pm = [INF] * (n + 1)
for v in range(n + 1):
    kids[v].sort(key=lambda c: ch[c])
C = 0
stack = []
for c in reversed(kids[0]):
    pm[c] = 0  # g[root] = 0
    stack.append(c)
while stack:
    v = stack.pop()
    p = par[v]
    if inS[v]:
        C += 1
        f[v] = min(f[p] + 1, pm[v] + C)
        g = f[v] - C + 1
    else:
        f[v] = f[p] + 1
        g = f[v] - C
    for c in reversed(kids[v]):
        pm[c] = min(pm[v], g)
        stack.append(c)
print(" ".join(str(f[x]) for x in a))
