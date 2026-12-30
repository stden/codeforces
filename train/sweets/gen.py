import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: N <= 7 конфет, чтобы brute.py перебирал быстро; M бывает и больше N.
print(rng.randint(1, 7), rng.randint(1, 9))
