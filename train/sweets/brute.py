# Эталон: перебираем все способы по шагам. Способ — последовательность съеденных конфет.
# Он закончен, когда конфеты кончились или съедено M штук; иначе продолжаем любой из оставшихся.
n, m = map(int, input().split())
ways = [()]
cnt = 0
while ways:
    nxt = []
    for w in ways:
        if len(w) == n or len(w) == m:
            cnt += 1
        else:
            nxt += [w + (c,) for c in range(n) if c not in w]
    ways = nxt
print(cnt)
