import sys

# Вариант 1: точная динамика по префиксам. Очевидно верно, но медленно.
# Время O(N·K·L) и память O(K·L), L ≤ 10^6 — длина ответа: строки копируются и сравниваются
# целиком, поэтому на полных ограничениях TLE. Быстрее — v2.py (фронтир) и b.py (жадность).
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
toks = data[2:2 + n]

# dp[j] — лучшая строка префикса, в котором удалено ровно j чисел.
# Строка лучше, если длиннее, а при равной длине лексикографически больше.
dp = [""] + [None] * k
for x in toks:
    new = [None] * (k + 1)
    for j in range(k + 1):
        cur = dp[j]
        if cur is None:
            continue
        keep = cur + x
        best = new[j]
        if best is None or len(keep) > len(best) or (len(keep) == len(best) and keep > best):
            new[j] = keep
        if j < k:
            best = new[j + 1]
            if best is None or len(cur) > len(best) or (len(cur) == len(best) and cur > best):
                new[j + 1] = cur
    dp = new
print(dp[k])
