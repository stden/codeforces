import sys
from itertools import product

n, m = map(int, sys.stdin.read().split())
# Эталон по определению: перебираем все массивы и проверяем условия.
cnt = 0
for a in product(range(1, m + 1), repeat=n):
    if len(set(a)) != n - 1:
        continue
    # ровно одна пара равных: n-1 различных значений и одно повторяется
    ok = False
    for i in range(n):
        if all(a[j] < a[j + 1] for j in range(i)) and all(a[j] > a[j + 1] for j in range(i, n - 1)):
            ok = True
            break
    if ok:
        cnt += 1
print(cnt % 998244353)
