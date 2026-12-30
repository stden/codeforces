# -*- coding: utf-8 -*-
from __future__ import division  # / делит дробно, как в Python 3
import math
import sys

# Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
# (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
# они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое,
# и случаи D < 0, D = 0, D > 0 различаются без погрешности.
# Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
# иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
# Время O(1), память O(1).
a, b, c = [int(round(float(s) * 1000)) for s in sys.stdin.read().split()]
d = b * b - 4 * a * c
if a == 0 and b == 0:
    print(-1 if c == 0 else 0)
elif a == 0:
    print("1 %.10f" % (-c / b))
elif d < 0:
    print(0)
elif d == 0:
    print("1 %.10f" % (-b / (2 * a)))
else:
    x1 = (-b - math.sqrt(d)) / (2 * a)
    x2 = (-b + math.sqrt(d)) / (2 * a)
    print("2 %.10f %.10f" % (min(x1, x2), max(x1, x2)))
