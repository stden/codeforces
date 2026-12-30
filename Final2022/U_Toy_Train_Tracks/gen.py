import random
import sys

rng = random.Random(int(sys.argv[1]))
# Иногда 0–1 прямых и до 25 поворотов (особый случай без прямых), иначе до 7 прямых и до 11 поворотов.
if rng.random() < 0.3:
    print(rng.randint(0, 1), rng.randint(4, 25))
else:
    print(rng.randint(0, 7), rng.randint(4, 11))
