import sys

# Эталон по определению двоичной записи: x = d_k * 2^k + ... + d_0 * 2^0.
# Начинаем со старшей степени двойки, не большей x; цифра — сколько раз
# степень помещается в остаток (вычитаем, пока помещается).
nums = list(map(int, sys.stdin.read().split()))
for x in nums[1:nums[0] + 1]:
    p = 1
    while p * 2 <= x:
        p *= 2
    s = ""
    while p > 0:
        d = 0
        while x >= p:
            x -= p
            d += 1
        s += str(d)
        p //= 2
    print(s)
