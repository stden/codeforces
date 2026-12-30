# -*- coding: utf-8 -*-
import sys

# Идея: format(x, "b") даёт запись x в двоичной системе без ведущих нулей, для 0 — "0".
# Большие числа (в тестах до 2^63) Python 2 сам хранит как long. Время O(T * log N).
nums = sys.stdin.read().split()
t = int(nums[0])
print("\n".join(format(int(s), "b") for s in nums[1:t + 1]))
