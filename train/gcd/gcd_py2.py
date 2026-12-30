# -*- coding: utf-8 -*-
import sys

# Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
# За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
# для чисел до 10^18 — не больше сотни.
a, b = map(int, sys.stdin.read().split())
while b > 0:
    a, b = b, a % b
print(a)
