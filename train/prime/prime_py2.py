# -*- coding: utf-8 -*-
from itertools import compress
from math import sqrt

# Решето Эратосфена: s[k] = 1, пока число k не вычеркнуто как составное; 0 и 1 не простые.
# Для каждого простого i <= sqrt(N) вычёркиваем кратные i, начиная с i * i:
# меньшие кратные i уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
# Срез s[i * i::i] вычёркивает все кратные i одной операцией, compress выбирает невычеркнутые k.
# Время O(N log log N), память O(N): 10^7 байт.
n = int(raw_input())
s = bytearray([1]) * (n + 1)
s[0] = s[1] = 0
for i in range(2, int(sqrt(n)) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(xrange(i * i, n + 1, i)))
print(" ".join(map(str, compress(xrange(n + 1), s))))
