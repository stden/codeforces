import sys
from itertools import product

data = sys.stdin.read().split()
T = int(data[0])
p = 1
ans = []
for _ in range(T):
    n, k = int(data[p]), int(data[p + 1])
    p += 2
    a = [int(x) for x in data[p:p + n]]
    p += n
    # Степени k^i больше max(a) использовать нельзя, поэтому шагов L = число степеней <= max(a).
    mx = max(a)
    L = 0
    while k ** L <= mx:
        L += 1
    # Эталон по определению: на каждом шаге либо пропуск (0), либо позиция 1..n.
    ok = False
    for steps in product(range(n + 1), repeat=L):
        v = [0] * n
        for i, c in enumerate(steps):
            if c:
                v[c - 1] += k ** i
        if v == a:
            ok = True
            break
    ans.append("YES" if ok else "NO")
print("\n".join(ans))
