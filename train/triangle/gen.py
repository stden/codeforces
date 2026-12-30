import random
import sys
from math import gcd

rng = random.Random(int(sys.argv[1]))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


# Один тест: выпуклая оболочка случайных точек с координатами до 10 по модулю
# (алгоритм Эндрю: нижняя и верхняя половины). Если оболочка вырождена — пробуем снова.
hull = []
while len(hull) < 3:
    c = rng.randint(1, 10)
    pts = sorted({(rng.randint(-c, c), rng.randint(-c, c)) for _ in range(rng.randint(3, 15))})
    hull = []
    for part in (pts, pts[::-1]):
        half = []
        for q in part:
            while len(half) >= 2 and cross(half[-2], half[-1], q) <= 0:
                half.pop()
            half.append(q)
        hull += half[:-1]
# Иногда добавляем целые точки на сторонах: тогда три соседние вершины лежат на одной прямой.
poly = []
for a, b in zip(hull, hull[1:] + hull[:1]):
    poly.append(a)
    g = gcd(b[0] - a[0], b[1] - a[1])
    for t in range(1, g):
        if rng.random() < 0.3:
            poly.append((a[0] + (b[0] - a[0]) // g * t, a[1] + (b[1] - a[1]) // g * t))
# Обход в любую сторону и с любой вершины.
if rng.random() < 0.5:
    poly.reverse()
r = rng.randrange(len(poly))
poly = poly[r:] + poly[:r]
print(len(poly))
for q in poly:
    print(*q)
