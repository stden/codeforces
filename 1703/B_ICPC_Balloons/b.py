import sys

data = sys.stdin.read().split()
t = int(data[0])
p = 1
ans = []
for _ in range(t):
    n = int(data[p])
    s = data[p + 1]
    p += 2
    # Каждая решённая задача даёт 1 шарик, первая команда, решившая её, получает ещё 1.
    ans.append(n + len(set(s)))
print("\n".join(map(str, ans)))
