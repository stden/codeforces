import sys
from itertools import permutations

nums = list(map(int, sys.stdin.read().split()))
n = nums[0]
c = nums[1:1 + (1 << n)]
# Эталон: каждый путь из 0 в 2^N - 1 задаётся порядком, в котором координаты
# становятся единицами. Перебираем все N! порядков и складываем числа на пути.
best = 0
for order in permutations(range(n)):
    v, s = 0, c[0]
    for j in order:
        v |= 1 << (n - 1 - j)  # координата A_(j+1) — бит 2^(N-1-j)
        s += c[v]
    best = max(best, s)
print(best)
