import sys
from math import isqrt

n = int(sys.stdin.read())
r = isqrt(n)
# Эталон: lo < sqrt(N) < hi, где lo = L / B, hi = (L + 1) / B, B = 10^400.
# Цепные дроби lo и hi считаем по определению (алгоритм Евклида); их общие начальные
# члены (кроме последнего общего, для надёжности) — члены цепной дроби sqrt(N).
# Период ищем как наименьший сдвиг p, при котором члены после a0 повторяются.


def cf(p, q):
    # Цепная дробь рационального числа p / q: целая часть, затем переворачиваем остаток.
    res = []
    while q:
        res.append(p // q)
        p, q = q, p % q
    return res


if r * r == n:
    print(f"[{r}]")
else:
    B = 10 ** 400
    L = isqrt(n * B * B)
    x, y = cf(L, B), cf(L + 1, B)
    k = 0
    while k < min(len(x), len(y)) and x[k] == y[k]:
        k += 1
    a = x[:k - 1]
    p = 1
    while any(a[i] != a[i + p] for i in range(1, len(a) - p)):
        p += 1
    assert len(a) > 3 * p, "мало членов: увеличьте B"
    s = ",".join(map(str, a[1:1 + p]))
    print(f"[{r};({s})]")
