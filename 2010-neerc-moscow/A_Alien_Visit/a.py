import math
import sys

data = sys.stdin.read().split()
n, r = int(data[0]), int(data[1])
a = sorted(map(int, data[2:2 + n]))
R = float(r)


def G(x):
    # Площадь круга радиуса R слева от прямой на расстоянии x от центра.
    x = max(-R, min(R, x))
    return x * math.sqrt(R * R - x * x) + R * R * math.asin(x / R) + R * R * math.pi / 2


total = 0.0
for i in range(n):
    # Полоса круга: от середины до предыдущего центра до середины до следующего.
    lo = (a[i - 1] + a[i]) / 2 - a[i] if i > 0 else -R
    hi = (a[i] + a[i + 1]) / 2 - a[i] if i < n - 1 else R
    total += G(hi) - G(lo)
print(f"{total:.10f}")
