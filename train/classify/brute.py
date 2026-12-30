import sys
from fractions import Fraction

x = list(map(int, sys.stdin.read().split()))
p = [(x[0], x[1]), (x[2], x[3]), (x[4], x[5]), (x[6], x[7])]
# Эталон: определения из условия проверяем по порядку, другими формулами, чем в решении.
# Стороны-векторы AB, BC, CD, DA.
s = [(p[(i + 1) % 4][0] - p[i][0], p[(i + 1) % 4][1] - p[i][1]) for i in range(4)]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def hit(i, j):
    # Пересекаются ли стороны i и j: решаем p[i] + t * s[i] = p[j] + u * s[j] точно, в дробях.
    det = cross(s[i], s[j])
    if det == 0:
        return False  # параллельные стороны не на одной прямой не пересекаются
    w = (p[j][0] - p[i][0], p[j][1] - p[i][1])
    t = Fraction(cross(w, s[j]), det)
    u = Fraction(cross(w, s[i]), det)
    return 0 <= t <= 1 and 0 <= u <= 1


lens = [u[0] ** 2 + u[1] ** 2 for u in s]
equal = len(set(lens)) == 1
right = all(s[i - 1][0] * s[i][0] + s[i - 1][1] * s[i][1] == 0 for i in range(4))
opposite = cross(s[0], s[2]) == 0 and cross(s[1], s[3]) == 0
some = any(cross(s[i], s[j]) == 0 for i in range(4) for j in range(i + 1, 4))
simple = not hit(0, 2) and not hit(1, 3)
# Внутренний угол меньше развёрнутого, если поворот в вершине идёт в ту же сторону,
# что и обход многоугольника (знак удвоенной площади по формуле шнурования).
area = sum(p[i][0] * p[(i + 1) % 4][1] - p[(i + 1) % 4][0] * p[i][1] for i in range(4))
convex = all(cross(s[i - 1], s[i]) * area > 0 for i in range(4))
if equal and right:
    print("square")
elif equal:
    print("rhombus")
elif right:
    print("rectangle")
elif opposite:
    print("parallelogram")
elif simple and convex and some:
    print("trapezoid")
elif simple and convex:
    print("convex polygon")
elif simple:
    print("non-convex polygon")
else:
    print("self-intersecting polyline")
