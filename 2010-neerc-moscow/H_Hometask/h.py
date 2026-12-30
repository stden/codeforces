import math

n = int(input())
# N! делится на N^2 <=> (N-1)! делится на N. Для простого N это не так (теорема Вильсона),
# для составного N — так, кроме N = 4 (3! = 6).
prime = n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
print("NO" if prime or n == 4 else "YES")
