import sys
from math import pi

# Сфера растёт неделю: R = V дюйм/ч · 24 · 7 ч / 12 = 14·V футов.
# Все центры на одной вертикали, поэтому сфера j закрывает на сфере i «шапку»: точки сферы i
# на высоте z лежат внутри сферы j при z > z0, если j выше, и при z < z0, если j ниже, где
# z0 = (Q_j − Q_i) / (2·(H_j − H_i)), Q = H² − R². По теореме Архимеда пояс сферы между
# высотами lo и hi имеет площадь 2πR·(hi − lo). Видимый пояс сферы i:
# lo = max(0, H_i − R_i, z0 по сферам ниже), hi = min(H_i + R_i, z0 по сферам выше). O(M²).
data = sys.stdin.read().split()
m = int(data[0])
rad = {}  # высота -> радиус; если сферы в одной точке, хватает большей
for i in range(m):
    h, v = float(data[1 + 2 * i]), float(data[2 + 2 * i])
    rad[h] = max(rad.get(h, 0.0), 14 * v)
hs = sorted(rad)
rs = [rad[h] for h in hs]
qs = [h * h - r * r for h, r in zip(hs, rs)]
ans = 0.0
for i in range(len(hs)):
    h, r, q = hs[i], rs[i], qs[i]
    lo = max([0.0, h - r] + [(q2 - q) / (2 * (h2 - h)) for h2, q2 in zip(hs[:i], qs[:i])])
    hi = min([h + r] + [(q2 - q) / (2 * (h2 - h)) for h2, q2 in zip(hs[i + 1:], qs[i + 1:])])
    if hi > lo:
        ans += 2 * pi * r * (hi - lo)
print(f"{ans:.6f}")
