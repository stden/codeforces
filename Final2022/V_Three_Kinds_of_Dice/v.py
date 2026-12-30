# Грань x против кости s набирает g_s(x) = P(s < x) + P(s = x)/2 очков, а кость D3 — среднее g
# по своим граням. Значит, пары (score(D3, D1), score(D3, D2)) — это выпуклая оболочка точек
# (g1(x), g2(x)) по целым x. Функции g ступенчатые, поэтому хватает x = 1, f и f + 1 для граней f.
# Обе координаты не убывают по x, и нижняя граница оболочки — выпуклая неубывающая ломаная от
# точки x = 1 до (1, 1). Первый ответ — min g2 при g1 >= 1/2, т. е. высота ломаной при g1 = 1/2;
# второй — max g1 при g2 <= 1/2, т. е. самая правая точка ломаной на высоте 1/2.
# Считаем в целых: g_s(x)·2|s| = bisect_left + bisect_right. O(n log n).
import sys
from bisect import bisect_left as bl
from bisect import bisect_right as br

d = sys.stdin.buffer.read().split()
n = int(d[0])
a, b = sorted(map(int, d[1:n + 1])), sorted(map(int, d[n + 2:]))
if sum(bl(b, x) + br(b, x) for x in a) < len(a) * len(b):
    a, b = b, a  # теперь a — D1, она сильнее b — D2
n, m = len(a), len(b)
h = []  # нижняя граница оболочки, точки в единицах 1/(2n) и 1/(2m)
for x in sorted({1} | set(a + b) | {v + 1 for v in a + b}):
    qx, qy = bl(a, x) + br(a, x), bl(b, x) + br(b, x)
    while len(h) > 1:
        (ox, oy), (px, py) = h[-2], h[-1]
        if (px - ox) * (qy - oy) > (py - oy) * (qx - ox):
            break
        h.pop()
    h.append((qx, qy))
for (x0, y0), (x1, y1) in zip(h, h[1:]):
    if x0 <= n < x1:
        r1 = (y0 + (y1 - y0) * (n - x0) / (x1 - x0)) / (2 * m)
    if y0 <= m < y1:
        r2 = (x0 + (x1 - x0) * (m - y0) / (y1 - y0)) / (2 * n)
print(f"{r1:.9f} {r2:.9f}")
