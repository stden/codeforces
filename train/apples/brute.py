import sys

# Эталон: перебираем все тройки x, y, z >= 1 и считаем те, где x + y + z <= n. O(n^3).
n = int(sys.stdin.read())
cnt = 0
for x in range(1, n + 1):
    for y in range(1, n + 1):
        for z in range(1, n + 1):
            if x + y + z <= n:
                cnt += 1
print(cnt)
