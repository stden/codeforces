# -*- coding: utf-8 -*-
import sys

# Сортируем встроенной сортировкой: O(n log n). Пузырёк из условия делает до
# n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: в Python это около 2 секунд, на грани лимита.
data = sys.stdin.read().split()
n = int(data[0])
a = sorted(map(int, data[1:1 + n]))
print(" ".join(map(str, a)))
