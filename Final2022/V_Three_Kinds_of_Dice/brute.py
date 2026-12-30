import sys
from fractions import Fraction as F
from itertools import product

# Эталон: кость D3 — распределение вероятностей на значениях 1..M+1, где M — наибольшая грань
# (большие числа ведут себя как M+1). Счёт D3 против кости — среднее по D3 счёта одной грани,
# а счёт грани считаем прямо по определению, сравнивая её со всеми гранями кости.
# Это линейная программа с двумя ограничениями (сумма вероятностей равна 1, ограничение на
# счёт), поэтому оптимум достигается в вершине: одно значение или смесь двух значений, при
# которой ограничение выполнено ровно. Перебираем все такие вершины в точных дробях. O(M²·n).
d = sys.stdin.read().split()
n = int(d[0])
a, b = list(map(int, d[1:n + 1])), list(map(int, d[n + 2:]))


def score(x, s):  # ожидаемые очки грани x против кости s
    return F(sum(2 * (x > y) + (x == y) for y in s), 2 * len(s))


def lowest(pts, c):  # min E[вторая координата] при E[первая координата] >= c
    res = min(q for p, q in pts if p >= c)
    for (p1, q1), (p2, q2) in product(pts, repeat=2):
        if p1 < c < p2:
            res = min(res, q1 + (q2 - q1) * (c - p1) / (p2 - p1))
    return res


if sum(score(x, b) for x in a) / len(a) < F(1, 2):
    a, b = b, a
pts = [(score(x, a), score(x, b)) for x in range(1, max(a + b) + 2)]
r1 = lowest(pts, F(1, 2))
# max E[g1] при E[g2] <= 1/2 — то же с противоположными знаками и переставленными координатами.
r2 = -lowest([(-q, -p) for p, q in pts], F(-1, 2))
print(f"{float(r1):.9f} {float(r2):.9f}")
