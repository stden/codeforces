import sys

# Эталон по определению: многоугольник выпуклый, если для каждой стороны все вершины
# лежат по одну сторону от прямой, на которой лежит эта сторона (на самой прямой — можно).
# Читает stdin и пишет в stdout, как в остальных задачах. O(n^2).
data = sys.stdin.read().split()
n = int(data[0])
p = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]
ok = True
for i in range(n):
    (ax, ay), (bx, by) = p[i], p[(i + 1) % n]
    s = [(bx - ax) * (cy - ay) - (by - ay) * (cx - ax) for cx, cy in p]
    if min(s) < 0 < max(s):
        ok = False
print("YES" if ok else "NO")
