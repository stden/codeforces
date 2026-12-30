# Вариант 1 (наивный): n раз ищем максимум среди оставшихся и переносим его в ответ.
# Сложность: O(n^2) по времени, O(n) по памяти. Для n <= 100 этого достаточно.
import sys

t = int(input())
ans = []
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    res = []
    while a:
        big = max(a)
        a.remove(big)
        res.append(big)
    ans.append(" ".join(map(str, res)))
sys.stdout.write("\n".join(ans) + "\n")
