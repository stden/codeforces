import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
# f[l][r] — значение, в которое сворачивается отрезок a[l..r] (0 — не сворачивается).
f = [[0] * n for _ in range(n)]
for i in range(n):
    f[i][i] = a[i]
for length in range(2, n + 1):
    for l in range(n - length + 1):
        r = l + length - 1
        for m in range(l, r):
            if f[l][m] and f[l][m] == f[m + 1][r]:
                f[l][r] = f[l][m] + 1
                break
# dp[i] — минимальная длина префикса из i элементов.
dp = [0] * (n + 1)
for i in range(1, n + 1):
    dp[i] = dp[i - 1] + 1
    for j in range(i):
        if f[j][i - 1]:
            dp[i] = min(dp[i], dp[j] + 1)
print(dp[n])
