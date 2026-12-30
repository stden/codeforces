# Цель стоит в (начальная клетка + сдвиг (dx, dy)), сдвиг известен из сигналов.
# Начальная клетка возможна, пока весь её путь был внутри поля — она лежит в прямоугольнике
# строк [lo_x, hi_x] и столбцов [lo_y, hi_y] — и пока её ещё не проверяли.
# Перебираем начальные клетки по порядку и сканируем текущее место каждой ещё возможной:
# каждое сканирование исключает одну начальную клетку, всего их не больше N·M ≤ 40000 < 50000.
n, m = map(int, input().split())
dx = dy = 0
lo_x, hi_x, lo_y, hi_y = 1, n, 1, m
step = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
found = False
for a in range(1, n + 1):
    for b in range(1, m + 1):
        if found or not (lo_x <= a <= hi_x and lo_y <= b <= hi_y):
            continue
        print(a + dx, b + dy, flush=True)
        s = input().strip()
        if s == "DETECTED":
            found = True
            continue
        dx += step[s][0]
        dy += step[s][1]
        lo_x, hi_x = max(lo_x, 1 - dx), min(hi_x, n - dx)
        lo_y, hi_y = max(lo_y, 1 - dy), min(hi_y, m - dy)
