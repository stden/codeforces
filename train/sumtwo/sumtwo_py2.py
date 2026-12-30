# -*- coding: utf-8 -*-
import sys

# Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
# Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
# Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
# Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
# Время O(n), память O(n).
data = sys.stdin.read().split()
n, x = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
i, j = 0, n - 1
while i <= j and a[i] + a[j] != x:
    if a[i] + a[j] < x:
        i += 1
    else:
        j -= 1
print("YES" if i <= j else "NO")
