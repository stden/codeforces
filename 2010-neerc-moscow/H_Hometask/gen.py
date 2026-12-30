import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: N до 3000, чтобы brute.py считал N! быстро; малые N чаще, там все особые случаи.
print(rng.choice([rng.randint(1, 20), rng.randint(1, 3000)]))
