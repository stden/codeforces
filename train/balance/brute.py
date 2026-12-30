import sys
from itertools import product

w = int(sys.stdin.read())
# Эталон: перебираем все раскладки гирек: 0 — не берём, -1 — на левую чашу, 1 — на правую.
# Гирьки весом от 2w и больше не нужны: самая тяжёлая из взятых гирек перевесила бы
# предмет вместе со всеми более лёгкими гирьками (их общий вес меньше её веса).
n = 1
while 3 ** n < 2 * w:
    n += 1
for xs in product((0, -1, 1), repeat=n):
    left = [k + 1 for k in range(n) if xs[k] == -1]
    right = [k + 1 for k in range(n) if xs[k] == 1]
    if w + sum(3 ** (k - 1) for k in left) == sum(3 ** (k - 1) for k in right):
        print(*left)
        print(*right)
        break
