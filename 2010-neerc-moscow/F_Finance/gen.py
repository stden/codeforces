import random
import sys

rng = random.Random(int(sys.argv[1]))
# Четыре разные недели текущего года по возрастанию. Иногда кучно у начала или конца года.
lo, hi = rng.choice([(1, 52), (1, 8), (45, 52), (1, 52)])
print(*sorted(rng.sample(range(lo, hi + 1), 4)))
