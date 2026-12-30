import sys

# Эталон: численно интегрируем длину объединения вертикальных отрезков по x.
data = sys.stdin.read().split()
n, r = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
steps = 20000
xmin, xmax = min(a) - r, max(a) + r
dx = (xmax - xmin) / steps
area = 0.0
for k in range(steps):
    x = xmin + (k + 0.5) * dx
    iv = []
    for c in a:
        d = r * r - (x - c) ** 2
        if d > 0:
            h = d ** 0.5
            iv.append((-h, h))
    iv.sort()
    length, cl, cr = 0.0, None, None
    for l, h in iv:
        if cr is None or l > cr:
            if cr is not None:
                length += cr - cl
            cl, cr = l, h
        else:
            cr = max(cr, h)
    if cr is not None:
        length += cr - cl
    area += length * dx
print(f"{area:.10f}")
