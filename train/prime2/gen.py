import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: p до 10 или до 3000 поровну, чтобы чаще попадались крайние p = 1, 2, 3, 4,
# а brute.py с перебором всех делителей считал быстро.
print(rng.randint(1, rng.choice([10, 3000])))
