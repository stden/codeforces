import sys
from collections import deque

data = sys.stdin.read().split()
n = int(data[0])
a = tuple(map(int, data[1:1 + n]))
# Эталон по определению: перебор в ширину по всем последовательностям операций.
seen = {a}
dq = deque([a])
best = len(a)
while dq:
    s = dq.popleft()
    best = min(best, len(s))
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            t = s[:i] + (s[i] + 1,) + s[i + 2:]
            if t not in seen:
                seen.add(t)
                dq.append(t)
print(best)
