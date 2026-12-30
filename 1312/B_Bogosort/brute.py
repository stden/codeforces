import sys
from itertools import permutations

nums = iter(map(int, sys.stdin.read().split()))
t = next(nums)
ans = []
for _ in range(t):
    n = next(nums)
    a = [next(nums) for _ in range(n)]
    # Эталон по определению: перебираем перестановки и берём первую хорошую.
    for p in permutations(a):
        if len({j - p[j - 1] for j in range(1, n + 1)}) == n:
            ans.append(" ".join(map(str, p)))
            break
print("\n".join(ans))
