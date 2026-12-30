# -*- coding: utf-8 -*-
import sys

# Идея: кладём числа последовательности в множество (хеш-таблицу). Проверка «есть ли x
# в множестве» занимает в среднем O(1), а поиск в списке — O(n): n * k = 1.5 * 10^9 — долго.
# Время O(n + k), память O(n + k).
data = sys.stdin.read().split()
n = int(data[0])
s = set(map(int, data[2:2 + n]))
print("\n".join("YES" if int(x) in s else "NO" for x in data[2 + n:]))
