# -*- coding: utf-8 -*-
# Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
# встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
# Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
fin = open("sort.in")
data = fin.read().split()
fin.close()
n = int(data[0])
cnt = [0] * 1001
for i in range(1, n + 1):
    cnt[int(data[i])] += 1
ans = []
for v in range(1, 1001):
    ans += [str(v)] * cnt[v]
fout = open("sort.out", "w")
fout.write(" ".join(ans) + "\n")
fout.close()
