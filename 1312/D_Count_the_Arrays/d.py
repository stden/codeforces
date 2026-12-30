import sys

MOD = 998244353
n, m = map(int, sys.stdin.read().split())
if n < 3:
    print(0)
    sys.exit()
# Одна пара равных элементов: выбираем n-1 различных значений C(m, n-1),
# дублируем одно из них, не максимальное (n-2 способа),
# остальные n-3 значения ставим слева или справа от пика (2^(n-3)).
num = 1
den = 1
for i in range(n - 1):
    num = num * (m - i) % MOD
    den = den * (i + 1) % MOD
ans = num * pow(den, MOD - 2, MOD) % MOD * (n - 2) % MOD * pow(2, n - 3, MOD) % MOD
print(ans)
