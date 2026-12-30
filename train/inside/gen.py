import random
import sys

rng = random.Random(int(sys.argv[1]))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


# Один тест: строго выпуклая оболочка случайных точек с координатами до 6 по модулю
# (алгоритм Эндрю: нижняя и верхняя половины). Если оболочка вырождена — пробуем снова.
hull = []
while len(hull) < 3:
    c = rng.randint(1, 6)
    pts = sorted({(rng.randint(-c, c), rng.randint(-c, c)) for _ in range(rng.randint(3, 12))})
    hull = []
    for part in (pts, pts[::-1]):
        half = []
        for q in part:
            while len(half) >= 2 and cross(half[-2], half[-1], q) <= 0:
                half.pop()
            half.append(q)
        hull += half[:-1]
# Обход в любую сторону и с любой вершины.
if rng.random() < 0.5:
    hull.reverse()
r = rng.randrange(len(hull))
hull = hull[r:] + hull[:r]
print(len(hull))
for q in hull:
    print(*q)
# Запросы в квадрате чуть больше многоугольника: часто попадают на вершины и стороны.
k = rng.randint(0, 10)
print(k)
for _ in range(k):
    print(rng.randint(-c - 1, c + 1), rng.randint(-c - 1, c + 1))
