# -*- coding: utf-8 -*-
import sys

# Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
# Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
# Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
# Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
n = int(sys.stdin.read())
r = 0
while (r + 1) * (r + 1) <= n:
    r += 1
if r * r == n:
    print("[%d]" % r)
else:
    m, d, a = 0, 1, r
    per = []
    while a != 2 * r:
        m = d * a - m
        d = (n - m * m) // d
        a = (r + m) // d
        per.append(a)
    print("[%d;(%s)]" % (r, ",".join(map(str, per))))
