# -*- coding: utf-8 -*-
import sys

nums = map(int, sys.stdin.read().split())
t = nums[0]
ans = []
for i in range(t):
    n, m = nums[1 + 2 * i], nums[2 + 2 * i]
    # Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    ans.append("YES" if n % m == 0 else "NO")
print("\n".join(ans))
