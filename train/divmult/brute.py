import sys
from collections import deque

a, b = map(int, sys.stdin.read().split())
# Эталон: обход в ширину по всем парам, которые можно получить действиями игры.
# Произведение пары не растёт, поэтому пар конечное число. Ответ — наименьшая пара.
seen = {(a, b)}
queue = deque([(a, b)])
while queue:
    x, y = queue.popleft()
    moves = [(y, x)]
    for d in range(2, x + 1):
        if x % d == 0:
            moves.append((x // d, y * d))
            if y % d == 0:
                moves.append((x // d, y // d))
    for m in moves:
        if m not in seen:
            seen.add(m)
            queue.append(m)
print(*min(seen))
