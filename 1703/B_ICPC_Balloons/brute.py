import sys

# Эталон: пошаговая симуляция решений в порядке s.
data = sys.stdin.read().split()
t = int(data[0])
p = 1
ans = []
for _ in range(t):
    n = int(data[p])
    s = data[p + 1]
    p += 2
    seen = set()
    total = 0
    for ch in s:
        total += 1
        if ch not in seen:
            seen.add(ch)
            total += 1
    ans.append(total)
print("\n".join(map(str, ans)))
