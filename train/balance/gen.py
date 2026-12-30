import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: вес предмета w до 2000, чтобы brute.py перебирал не больше 3^8 раскладок.
print(rng.randint(1, rng.choice([10, 100, 2000])))
