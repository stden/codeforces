import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: a и b до 60, чтобы brute.py быстро обошёл все пары игры.
print(rng.randint(1, rng.choice([5, 20, 60])), rng.randint(1, rng.choice([5, 20, 60])))
