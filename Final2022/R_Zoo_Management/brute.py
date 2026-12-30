# Эталон: обход в ширину по расстановкам животных. Ход — перестановка s вершин, где каждая сдвинутая
# вершина v уходит в соседнюю s[v], и s[s[v]] != v (иначе туннель используется дважды). Это ровно
# одновременные повороты по непересекающимся циклам длины не меньше 3. Перебор всех n! перестановок,
# для маленьких n.
import sys
from itertools import permutations

d = list(map(int, sys.stdin.read().split()))
n = d[0]
b, e = tuple(d[2:2 * n + 2:2]), tuple(d[3:2 * n + 2:2])
E = {(x - 1, y - 1) for x, y in zip(d[2 * n + 2::2], d[2 * n + 3::2])}
E |= {(y, x) for x, y in E}
moves = [s for s in permutations(range(n))
         if all(s[v] == v or (v, s[v]) in E and s[s[v]] != v for v in range(n))]
seen, todo = {b}, [b]
for a in todo:
    for s in moves:
        c = [0] * n
        for v in range(n):
            c[s[v]] = a[v]
        c = tuple(c)
        if c not in seen:
            seen.add(c)
            todo.append(c)
print("possible" if e in seen else "impossible")
