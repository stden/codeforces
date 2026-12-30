import sys
from fractions import Fraction

# Эталон по определению: точные дроби, Fraction("0.1") — ровно 1/10, без погрешности.
a, b, c = map(Fraction, sys.stdin.read().split())
print("YES" if a + b == c else "NO")
