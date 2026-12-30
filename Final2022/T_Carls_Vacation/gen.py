import random
import sys

rng = random.Random(int(sys.argv[1]))
# Две пирамиды: ребро основания с целыми концами в [-k, k] (k = 3 или 8), высота от 1 до 10.
# Повторяем, пока основания не перестанут перекрываться по площади. При малых k часто бывают
# касания по стороне или в углу.
k = rng.choice([3, 8])


def pyramid():
    while True:
        x1, y1, x2, y2 = (rng.randint(-k, k) for _ in range(4))
        if (x1, y1) != (x2, y2):
            return x1, y1, x2, y2, rng.randint(1, 10)


def square(x1, y1, x2, y2, h):
    dx, dy = x2 - x1, y2 - y1
    return [(x1, y1), (x2, y2), (x2 - dy, y2 + dx), (x1 - dy, y1 + dx)]


def apart(a, b):
    # Квадрат b лежит целиком справа от прямой какой-то стороны квадрата a (или на ней);
    # для выпуклых многоугольников это и значит, что площадь пересечения 0.
    return any(
        all((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1) <= 0 for x, y in b)
        for (x1, y1), (x2, y2) in zip(a, a[1:] + a[:1])
    )


while True:
    p, q = pyramid(), pyramid()
    if apart(square(*p), square(*q)) or apart(square(*q), square(*p)):
        break
print(*p)
print(*q)
