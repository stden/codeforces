import sys

# Эталон: перебираем все пары индексов i <= j (индексы могут совпадать). O(n^2).
data = sys.stdin.read().split()
n, x = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
ok = any(a[i] + a[j] == x for i in range(n) for j in range(i, n))
print("YES" if ok else "NO")
