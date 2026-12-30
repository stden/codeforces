import sys
from itertools import combinations

# Эталон: перебираем все подмножества нужной длины и берём максимальное число.
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
s = data[2:2 + n]
best = max(int("".join(s[i] for i in idx)) for idx in combinations(range(n), n - k))
print(best)
