import sys
from functools import lru_cache

# Эталон по определению: полный перебор игры.
# Состояние замка: (число защитников, тип последней атаки: 0 нет, 1 смешанная, 2 пехота, 3 конница).
data = sys.stdin.read().split()
p = 0
t = int(data[p])
p += 1
out = []
for _ in range(t):
    n, x, y, z = map(int, data[p:p + 4])
    p += 4
    a = tuple(map(int, data[p:p + n]))
    p += n
    dd = (0, x, y, z)

    @lru_cache(None)
    def win(st, dd=dd):
        # Выигрышна ли позиция для игрока, который ходит сейчас.
        for i, (v, last) in enumerate(st):
            if v == 0:
                continue
            for T in (1, 2, 3):
                if T == last and T != 1:
                    continue
                nv = max(0, v - dd[T])
                ns = tuple(sorted(st[:i] + ((nv, T),) + st[i + 1:]))
                if not win(ns):
                    return True
        return False

    cnt = 0
    for i in range(n):
        if a[i] == 0:
            continue
        for T in (1, 2, 3):
            nv = max(0, a[i] - dd[T])
            st = tuple(sorted(tuple((a[j], 0) if j != i else (nv, T) for j in range(n))))
            if not win(st):
                cnt += 1
    out.append(str(cnt))
print("\n".join(out))
