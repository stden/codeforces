import sys

# Эталон по определению: точка лежит в выпуклом многоугольнике, если она по одну сторону
# от всех его сторон. Для каждой стороны считаем знак векторного произведения:
# есть и плюс, и минус — снаружи; иначе есть ноль — на границе; иначе внутри. O(N·K).
v = list(map(int, sys.stdin.read().split()))
n = v[0]
p = [(v[1 + 2 * i], v[2 + 2 * i]) for i in range(n)]
k = v[2 * n + 1]
ans = []
for t in range(k):
    q = (v[2 * n + 2 + 2 * t], v[2 * n + 3 + 2 * t])
    cs = []
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]
        cs.append((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]))
    if min(cs) < 0 < max(cs):
        ans.append("OUTSIDE")
    elif 0 in cs:
        ans.append("BORDER")
    else:
        ans.append("INSIDE")
print("\n".join(ans))
