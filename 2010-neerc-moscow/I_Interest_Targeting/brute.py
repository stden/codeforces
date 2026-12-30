import sys

# Эталон: для каждого показа просматриваем все прогнозы той же пары (user_id, category_id)
# с create_time < show_time и берём ближайший по времени. O(n · m).
data = list(map(int, sys.stdin.read().split()))
n, m = data[0], data[1]
ints = [data[2 + 4 * i:6 + 4 * i] for i in range(n)]
rows = []
for j in range(m):
    u, c, adv, show, click = data[2 + 4 * n + 5 * j:7 + 4 * n + 5 * j]
    best = None
    for iu, ic, t, ctr in ints:
        if iu == u and ic == c and t < show and (best is None or show - t < show - best[0]):
            best = (t, ctr)
    if best:
        rows.append((best[1], u, c, best[0], adv, show, click))
rows.sort()
print(len(rows))
for ctr, u, c, t, adv, show, click in rows:
    print(u, c, t, ctr, adv, show, click)
