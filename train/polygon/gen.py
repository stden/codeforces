import math
import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: простой многоугольник из 3..8 вершин с координатами от -3 до 3.
# Случайные точки сортируем по углу вокруг центра c с полуцелыми координатами.
# Если от каждой вершины к следующей угол вокруг c растёт меньше чем на 180 градусов,
# многоугольник звёздный относительно c, а значит, простой. Иначе пробуем снова.
while True:
    n = rng.randint(3, 8)
    p = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
    cx, cy = rng.randint(-3, 2) + 0.5, rng.randint(-3, 2) + 0.5
    p.sort(key=lambda q: math.atan2(q[1] - cy, q[0] - cx))
    nxt = p[1:] + p[:1]  # следующая вершина для каждой
    if all((a[0] - cx) * (b[1] - cy) - (a[1] - cy) * (b[0] - cx) > 0 for a, b in zip(p, nxt)):
        break
# Случайная начальная вершина и случайное направление обхода.
k = rng.randrange(n)
p = p[k:] + p[:k]
if rng.random() < 0.5:
    p.reverse()
print(n)
for x, y in p:
    print(x, y)
