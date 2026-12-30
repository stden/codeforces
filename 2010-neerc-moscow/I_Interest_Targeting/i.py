import sys
from bisect import bisect_left
from collections import defaultdict

# Для каждой пары (user_id, category_id) храним прогнозы, отсортированные по create_time.
# Показу подходит прогноз этой пары с наибольшим create_time < show_time — бинарный поиск.
# Склеенные строки сортируем по (heuristic_ctr, user_id, category_id, create_time, adv_id, show_time).
# Время O((n + m) log n).
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
nums = list(map(int, data[2:2 + 4 * n + 5 * m]))
ints = defaultdict(list)  # (user, category) -> [(create_time, ctr)]
for i in range(0, 4 * n, 4):
    u, c, t, ctr = nums[i:i + 4]
    ints[(u, c)].append((t, ctr))
for v in ints.values():
    v.sort()
times = {key: [t for t, _ in v] for key, v in ints.items()}
rows = []
for i in range(4 * n, 4 * n + 5 * m, 5):
    u, c, adv, show, click = nums[i:i + 5]
    k = bisect_left(times.get((u, c), []), show) - 1  # последний create_time < show
    if k >= 0:
        t, ctr = ints[(u, c)][k]
        rows.append((ctr, u, c, t, adv, show, click))
rows.sort()
out = [str(len(rows))] + [f"{u} {c} {t} {ctr} {adv} {show} {cl}" for ctr, u, c, t, adv, show, cl in rows]
print("\n".join(out))
