# -*- coding: utf-8 -*-
# Разбираем случаи от общего к частному, всё в целых числах.
# 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
# 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
# 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
#    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
#    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
# Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
# Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
import sys

x = list(map(int, sys.stdin.read().split()))
a, b, c, d = (x[0], x[1]), (x[2], x[3]), (x[4], x[5]), (x[6], x[7])


def vec(p, q):
    # Вектор из точки p в точку q.
    return q[0] - p[0], q[1] - p[1]


def cross(u, v):
    # Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    # Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
    return u[0] * v[0] + u[1] * v[1]


def left(p, q, r):
    # Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
    return cross(vec(p, q), vec(p, r)) > 0


def meet(p, q, r, s):
    # Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
    return left(p, q, r) != left(p, q, s) and left(r, s, p) != left(r, s, q)


ab, bc, cd, da = vec(a, b), vec(b, c), vec(c, d), vec(d, a)
par = (cross(ab, cd) == 0) + (cross(bc, da) == 0)
eq = dot(ab, ab) == dot(bc, bc)
rt = dot(ab, bc) == 0
if meet(a, b, c, d) or meet(b, c, d, a):
    print("self-intersecting polyline")
elif not meet(a, c, b, d):
    print("non-convex polygon")
elif par == 0:
    print("convex polygon")
elif par == 1:
    print("trapezoid")
elif eq and rt:
    print("square")
elif eq:
    print("rhombus")
elif rt:
    print("rectangle")
else:
    print("parallelogram")
