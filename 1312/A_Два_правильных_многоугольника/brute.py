import sys
from itertools import combinations

nums = iter(map(int, sys.stdin.read().split()))


def is_regular(vs, n):
    # Вершины равномерно расположены по кругу, если все шаги между соседними одинаковы.
    st = {(vs[(j + 1) % len(vs)] - vs[j]) % n for j in range(len(vs))}
    return len(st) == 1


t = next(nums)
ans = []
for _ in range(t):
    n, m = next(nums), next(nums)
    # Эталон по определению: перебираем все наборы из m вершин n-угольника.
    ok = any(is_regular(vs, n) for vs in combinations(range(n), m))
    ans.append("YES" if ok else "NO")
print("\n".join(ans))
