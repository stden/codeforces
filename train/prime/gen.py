import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: N до 10 или до 400 поровну, чтобы чаще попадались крайние N = 1, 2, 3, 4,
# а brute.py с перебором делителей считал быстро.
print(rng.randint(1, rng.choice([10, 400])))
