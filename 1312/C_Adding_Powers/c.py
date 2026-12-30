import sys

data = sys.stdin.read().split()
T = int(data[0])
p = 1
ans = []
for _ in range(T):
    n, k = int(data[p]), int(data[p + 1])
    a = list(map(int, data[p + 2:p + 2 + n]))
    p += 2 + n
    # В каждом разряде base-k сумма цифр по всем a_j должна быть не больше 1.
    # 10^16 < 2^54, поэтому 60 разрядов хватает.
    ok = all(sum(x // k**i % k for x in a) <= 1 for i in range(60))
    ans.append("YES" if ok else "NO")
print("\n".join(ans))
