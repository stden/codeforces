import sys

# Три нажатия кнопки ничего не меняют, а порядок нажатий не важен, поэтому кнопка j нажимается
# x_j ∈ {0, 1, 2} раз. Лампе цвета R/G/B нужно d = 0/2/1 нажатий (по модулю 3): лампа с кнопками
# u, v даёт ребро x_u + x_v ≡ d, лампа с одной кнопкой u — петлю x_u + x_u ≡ 2d (это x_u ≡ d,
# так как 2 обратимо по модулю 3), лампа без кнопок должна быть красной. В компоненте графа
# кнопок значение корня t задаёт все остальные (x_v = d − x_u): обходом в ширину пробуем t = 0, 1, 2
# и берём наименьшую сумму без противоречий. Время и память O(l + b).
INF = float("inf")
data = sys.stdin.buffer.read().split()
l, b = int(data[0]), int(data[1])
own = [[] for _ in range(l)]  # кнопки каждой лампы
p = 3
for j in range(b):
    k = int(data[p])
    for i in data[p + 1:p + 1 + k]:
        own[int(i) - 1].append(j)
    p += k + 1
adj = [[] for _ in range(b)]
ans = 0
for c, bs in zip(data[2], own):
    d = -b"RGB".index(c) % 3
    if len(bs) == 1:
        bs, d = bs * 2, 2 * d
    if bs:
        u, v = bs
        adj[u].append((v, d))
        adj[v].append((u, d))
    elif d:
        ans = INF


def run(x, r, t):
    # Обход компоненты кнопки r при x_r = t: сумма нажатий или INF, если условие где-то нарушено.
    x[r] = t
    q, ok = [r], True
    for u in q:
        for v, d in adj[u]:
            if x[v] < 0:
                x[v] = (d - x[u]) % 3
                q.append(v)
            ok = ok and x[v] == (d - x[u]) % 3
    return sum(x[u] for u in q) if ok else INF


xs = [[-1] * b for _ in range(3)]  # x_j для каждого значения корня
for r in range(b):
    if xs[0][r] < 0:
        ans += min(run(xs[t], r, t) for t in range(3))
print(ans if ans < INF else "impossible")
