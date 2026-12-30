import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: 0 <= A, B и A + B <= 2^63 - 1. Длина суммы случайная, чтобы попадались
# и маленькие числа, и числа у границы 64-битного типа.
s = rng.randint(0, (2 ** 63 - 1) >> rng.randint(0, 63))
a = rng.randint(0, s)
print(a, s - a)
