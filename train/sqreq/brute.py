import sys
from fractions import Fraction

# Эталон: точные дроби, формулу корней не используем. Корень ищем делением отрезка
# пополам по смене знака f(x) = ax^2 + bx + c. Все корни лежат в [-m, m],
# m = 1 + max(|b|, |c|) / |a| (оценка Коши), для линейного уравнения m = 1 + |c / b|.
a, b, c = map(Fraction, sys.stdin.read().split())


def f(x):
    return (a * x + b) * x + c


def root(lo, hi):
    # f монотонна на [lo, hi], а f(lo) и f(hi) разных знаков (одно из них может быть 0).
    for _ in range(100):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (f(lo) > 0):
            lo = mid
        else:
            hi = mid
    return lo


if a == 0 and b == 0:
    ans = [-1 if c == 0 else 0]  # 0 = 0 при любом x или c = 0 при c != 0
elif a == 0:
    m = 1 + abs(c / b)
    ans = [1, root(-m, m)]
else:
    m = 1 + max(abs(b), abs(c)) / abs(a)
    v = -b / (2 * a)  # вершина параболы: слева и справа от неё f монотонна
    if f(v) == 0:
        ans = [1, v]
    elif (f(v) > 0) == (a > 0):
        ans = [0]  # вершина по ту же сторону от оси, куда смотрят ветви
    else:
        ans = [2, root(v - 2 * m, v), root(v, v + 2 * m)]
print(ans[0], *(f"{float(x):.10f}" for x in ans[1:]))
