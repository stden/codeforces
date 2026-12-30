import sys
from math import dist

# Эталон: путь — отрезок по грани от вершины A1 до точки P на стороне первого основания, отрезок
# по земле до точки Q на стороне второго основания и отрезок по грани до вершины A2. Для каждой
# из 16 пар сторон ищем минимум длины |A1P| + |PQ| + |QA2| прямо в трёхмерных координатах по
# долям t1, t2 ∈ [0, 1] (P = a + t1·(b − a)) вложенным поиском золотым сечением: длина выпукла
# по паре (t1, t2), поэтому минимум по t2 при фиксированном t1 — тоже выпуклая функция t1.
G = (5 ** 0.5 - 1) / 2
v = list(map(int, sys.stdin.read().split()))


def golden(f):
    # Минимум выпуклой функции на [0, 1]: отрезок сжимается в 1/G раз за шаг.
    lo, hi = 0.0, 1.0
    a, b = hi - G, G
    fa, fb = f(a), f(b)
    for _ in range(50):
        if fa < fb:
            hi, b, fb = b, a, fa
            a = hi - G * (hi - lo)
            fa = f(a)
        else:
            lo, a, fa = a, b, fb
            b = lo + G * (hi - lo)
            fb = f(b)
    return min(fa, fb)


def pyramid(x1, y1, x2, y2, h):
    # Вершина в 3D и стороны основания; поворот ребра на 90° влево ведёт вглубь основания.
    z0, z1 = complex(x1, y1), complex(x2, y2)
    d = (z1 - z0) * 1j
    zs = [z0, z1, z1 + d, z0 + d]
    c = (z0 + z1 + d) / 2
    pts = [(z.real, z.imag, 0.0) for z in zs]
    return (c.real, c.imag, h), [(pts[i], pts[(i + 1) % 4]) for i in range(4)]


def at(a, b, t):
    return tuple(p + t * (q - p) for p, q in zip(a, b))


top1, sides1 = pyramid(*v[:5])
top2, sides2 = pyramid(*v[5:])
ans = min(
    golden(
        lambda t1, a=a, b=b, c=c, d=d: (
            dist(top1, at(a, b, t1))
            + golden(lambda t2, a=a, b=b, c=c, d=d, t1=t1: dist(at(a, b, t1), at(c, d, t2)) + dist(at(c, d, t2), top2))
        )
    )
    for a, b in sides1 for c, d in sides2
)
print(f"{ans:.9f}")
