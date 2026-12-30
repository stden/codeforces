import sys

data = sys.stdin.read().split()
n = int(data[0])
# Эталон по определению: k простое, если у него ровно два делителя — 1 и само k (у единицы делитель один).
ans = [k for k in range(1, n + 1) if sum(k % d == 0 for d in range(1, k + 1)) == 2]
print(" ".join(map(str, ans)))
