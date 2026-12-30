import random
import sys
from itertools import combinations

rng = random.Random(int(sys.argv[1]))
# Один тест: четыре точки, никакие три не на одной прямой, координаты от -100 до 100.
# Строим ABCD с AB || CD: при k = 1 это параллелограмм (бывает квадратом, ромбом,
# прямоугольником), иначе трапеция. Иногда берём случайные точки или перемешиваем вершины,
# чтобы получались и остальные ответы.


def point(r):
    return rng.randint(-r, r), rng.randint(-r, r)


def ok(p):
    if any(abs(c) > 100 for q in p for c in q):
        return False
    for i, j, k in combinations(range(4), 3):
        if (p[j][0] - p[i][0]) * (p[k][1] - p[i][1]) == (p[k][0] - p[i][0]) * (p[j][1] - p[i][1]):
            return False
    return True


while True:
    r = rng.choice([2, 3, 5, 50])
    a, u = point(r), point(r)
    v = rng.choice([point(r), (-u[1], u[0]), (u[1], u[0]), (-2 * u[1], 2 * u[0])])
    k = rng.choice([1, 1, 2, 3])
    p = [a, (a[0] + u[0], a[1] + u[1]),
         (a[0] + v[0] + k * u[0], a[1] + v[1] + k * u[1]), (a[0] + v[0], a[1] + v[1])]
    if rng.random() < 0.3:
        p = [point(r) for _ in range(4)]
    if rng.random() < 0.3:
        rng.shuffle(p)
    if ok(p):
        break
for q in p:
    print(*q)
