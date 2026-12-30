import sys

# Эталон: обход в глубину по всем строкам из S, L, R (не больше s прямых и c поворотов).
# Начинаем в клетке (0, 0) лицом на восток; буква поворачивает направление, затем шаг в соседнюю
# клетку. Ветка обрывается, если клетка занята или до (0, 0) дальше, чем осталось деталей.
# Петля найдена, когда вернулись в (0, 0) снова лицом на восток. Печатаем самую длинную. Для малых s и c.
sys.setrecursionlimit(10000)
s, c = map(int, sys.stdin.read().split())
best = ""
seen = {(0, 0)}


def dfs(x, y, dx, dy, path, s, c):
    global best
    for ch in "SLR":
        if (s if ch == "S" else c) == 0:
            continue
        ndx, ndy = {"S": (dx, dy), "L": (-dy, dx), "R": (dy, -dx)}[ch]
        nx, ny, p = x + ndx, y + ndy, path + ch
        ns, nc = s - (ch == "S"), c - (ch != "S")
        if (nx, ny) == (0, 0):
            if (ndx, ndy) == (1, 0) and len(p) > len(best):
                best = p
        elif (nx, ny) not in seen and abs(nx) + abs(ny) <= ns + nc:
            seen.add((nx, ny))
            dfs(nx, ny, ndx, ndy, p, ns, nc)
            seen.remove((nx, ny))


dfs(0, 0, 1, 0, "", s, c)
print(best)
