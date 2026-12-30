import sys
from collections import deque

# Эталон: обход в ширину по раскраскам ламп (R, G, B = 0, 1, 2), ход — нажатие одной кнопки.
# Наименьшее число нажатий — расстояние до раскраски «все красные». Для l до 6–7.
data = sys.stdin.read().split()
l, b = int(data[0]), int(data[1])
start = tuple("RGB".index(ch) for ch in data[2])
btns, p = [], 3
for _ in range(b):
    k = int(data[p])
    btns.append([int(x) - 1 for x in data[p + 1:p + 1 + k]])
    p += k + 1
dist = {start: 0}
q = deque([start])
while q:
    s = q.popleft()
    for lights in btns:
        t = list(s)
        for i in lights:
            t[i] = (t[i] + 1) % 3
        t = tuple(t)
        if t not in dist:
            dist[t] = dist[s] + 1
            q.append(t)
print(dist.get((0,) * l, "impossible"))
