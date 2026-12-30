import sys
from math import isqrt

n = int(sys.stdin.read())
r = isqrt(n)
# Если N — точный квадрат, дробь конечна: [r], где r = isqrt(N).
# Иначе храним остаток в виде x = (sqrt(N) + m) / d с целыми m и d (сначала m = 0, d = 1):
# очередной член a = (r + m) // d, а 1 / (x - a) = (sqrt(N) + m') / d', где
# m' = d * a - m и d' = (N - m' * m') / d (деление всегда нацело).
# Период цепной дроби sqrt(N) начинается сразу после a0 = r и кончается членом 2 * r.
# Сложность O(длины периода); при N <= 1000 период не длиннее 60 членов.
if r * r == n:
    print(f"[{r}]")
else:
    m, d, a = 0, 1, r
    per = []
    while a != 2 * r:
        m = d * a - m
        d = (n - m * m) // d
        a = (r + m) // d
        per.append(a)
    s = ",".join(map(str, per))
    print(f"[{r};({s})]")
