import random
import sys

rng = random.Random(int(sys.argv[1]))
# Печатает один тест в stdout, соблюдая ограничения условия.
print(rng.randint(1, 100))
