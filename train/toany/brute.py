import sys

DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# Эталон по определению записи в системе с основанием b: x = d_k * b^k + ... + d_0.
# Начинаем со старшей степени b, не большей x; цифра — сколько раз
# степень помещается в остаток (вычитаем, пока помещается).
nums = list(map(int, sys.stdin.read().split()))
for i in range(0, len(nums), 2):
    x, b = nums[i], nums[i + 1]
    p = 1
    while p * b <= x:
        p *= b
    s = ""
    while p > 0:
        d = 0
        while x >= p:
            x -= p
            d += 1
        s += DIG[d]
        p //= b
    print(s)
