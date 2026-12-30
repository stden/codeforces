import sys

w = int(sys.stdin.read())
# Эталон прямо по условию: перебираем вес первой части.
print("YES" if any(a % 2 == 0 and (w - a) % 2 == 0 for a in range(1, w)) else "NO")
