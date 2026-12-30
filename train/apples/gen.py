import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: n от 3 до 30, чтобы перебор троек в brute.py работал мгновенно.
print(rng.randint(3, 30))
