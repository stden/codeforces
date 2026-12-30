import sys

nums = iter(map(int, sys.stdin.read().split()))
t = next(nums)
ans = []
for _ in range(t):
    n, m = next(nums), next(nums)
    # Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    ans.append("YES" if n % m == 0 else "NO")
print("\n".join(ans))
