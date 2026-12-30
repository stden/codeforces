import sys
from math import pi, sqrt

# Эталон: для каждой сферы берём все высоты, где её граница может смениться (полюса, земля и
# высоты пересечения с другими сферами), и для каждого куска проверяем середину напрямую:
# точка сферы на этой высоте не под землёй и не лежит строго внутри другой сферы.
# Видимый кусок высоты dz даёт площадь 2πR·dz (теорема Архимеда).
data = sys.stdin.read().split()
m = int(data[0])
sp = [(float(data[1 + 2 * i]), 14 * float(data[2 + 2 * i])) for i in range(m)]
ans = 0.0
for i, (h, r) in enumerate(sp):
    if r == 0:
        continue
    cuts = {h - r, h + r, 0.0}
    for h2, r2 in sp:
        if h2 != h:  # плоскость пересечения: r² − (z − h)² + (z − h2)² = r2²
            cuts.add((r2 * r2 - r * r + h * h - h2 * h2) / (2 * (h - h2)))
    zs = sorted(z for z in cuts if h - r <= z <= h + r)
    for a, b in zip(zs, zs[1:]):
        z = (a + b) / 2
        x = sqrt(max(0.0, r * r - (z - h) ** 2))
        inside = any(j != i and x * x + (z - h2) ** 2 < r2 * r2 - 1e-12 for j, (h2, r2) in enumerate(sp))
        # Совпадающие сферы: видна только первая из них.
        inside = inside or any(j < i and (h2, r2) == (h, r) for j, (h2, r2) in enumerate(sp))
        if z > 0 and not inside:
            ans += 2 * pi * r * (b - a)
print(f"{ans:.6f}")
