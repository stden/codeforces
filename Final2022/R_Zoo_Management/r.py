# Ход — повороты животных по непересекающимся циклам, а мост не лежит ни на одном цикле. Режем граф
# мостами на компоненты рёберной двусвязности: в каждой мультимножества b и e должны совпасть. Дальше
# смотрим на группу G, которую порождают повороты циклов компоненты C:
# - одна вершина — ничего не двигается;
# - C — простой цикл — только повороты: e по циклу должна быть подстрокой b + b;
# - иначе G содержит все чётные перестановки C: в тета-графе (два цикла с общим путём) произведение
#   поворотов даёт транспозицию, в «восьмёрке» (два цикла с общей вершиной) коммутатор даёт 3-цикл,
#   а каждое следующее ухо расширяет группу на свои вершины. Поворот цикла чётной длины — нечётная
#   перестановка, поэтому при чётном цикле в C годится любая перестановка, а если C — кактус из
#   нечётных циклов и типы животных в C различны, перестановка b -> e должна быть чётной.
#   Повтор типа это снимает: двух одинаковых животных можно поменять местами.
# Обход в глубину на явном стеке: обратное ребро (u, a) покрывает рёбра дерева на пути u..a.
# Покрытие 0 — мост, покрытие 2 и больше — два цикла с общим ребром, то есть есть чётный цикл.
# O(n log n + m) из-за сортировки.
import sys

d = list(map(int, sys.stdin.buffer.read().split()))
n = d[0]
b, e = d[2:2 * n + 2:2], d[3:2 * n + 2:2]
X = [x - 1 for x in d[2 * n + 2::2]]
Y = [y - 1 for y in d[2 * n + 3::2]]
adj = [[] for _ in range(n)]
for x, y in zip(X, Y):
    adj[x].append(y)
    adj[y].append(x)

par, dep, cov, vis, order = [-1] * n, [0] * n, [0] * n, [0] * n, []
for s in range(n):
    st = [s]
    while st:
        v = st.pop()
        if vis[v]:
            continue
        vis[v] = 1
        order.append(v)
        if par[v] >= 0:
            dep[v] = dep[par[v]] + 1
        for w in adj[v]:
            if not vis[w]:
                par[w] = v
                st.append(w)

back = []
for x, y in zip(X, Y):
    if par[x] != y and par[y] != x:
        if dep[x] < dep[y]:
            x, y = y, x
        back.append((x, y))
        cov[x] += 1
        cov[y] -= 1
for v in reversed(order):
    if par[v] >= 0:
        cov[par[v]] += cov[v]

comp, k = [0] * n, 0
for v in order:
    if par[v] >= 0 and cov[v]:
        comp[v] = comp[par[v]]
    else:
        comp[v], k = k, k + 1

cnt, ev, dup, sg, cyc = [0] * k, [0] * k, [0] * k, [0] * k, [None] * k
for v in range(n):
    if cov[v] >= 2:
        ev[comp[v]] = 1
for u, a in back:
    c = comp[u]
    cnt[c] += 1
    cyc[c] = (u, a)
    if (dep[u] - dep[a]) % 2:
        ev[c] = 1

kb = [comp[v] << 20 | b[v] for v in range(n)]
ke = [comp[v] << 20 | e[v] for v in range(n)]
ob = sorted(range(n), key=kb.__getitem__)
oe = sorted(range(n), key=ke.__getitem__)
ok = all(kb[i] == ke[j] for i, j in zip(ob, oe))
for i, j in zip(ob, ob[1:]):
    if kb[i] == kb[j]:
        dup[comp[i]] = 1

# to[v] — откуда приходит животное в v; чётность перестановки по компонентам: длина цикла минус 1.
to = [0] * n
for i, j in zip(oe, ob):
    to[i] = j
seen = [0] * n
for s in range(n):
    if seen[s]:
        continue
    seen[s] = 1
    v = to[s]
    while v != s:
        seen[v] = 1
        sg[comp[s]] ^= 1
        v = to[v]

for c in range(k):
    if not ok:
        break
    if cnt[c] >= 2:
        ok = ev[c] or dup[c] or not sg[c]
    elif cnt[c] == 1:
        u, a = cyc[c]
        p = [u]
        while p[-1] != a:
            p.append(par[p[-1]])
        ok = "".join(f",{e[v]}" for v in p) + "," in "".join(f",{b[v]}" for v in p * 2) + ","
print("possible" if ok else "impossible")
