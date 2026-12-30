import random
import sys

rng = random.Random(int(sys.argv[1]))
# Двоичная строка длины от 1 до 12; иногда из одной буквы.
n = rng.randint(1, 12)
alpha = rng.choice(["01", "01", "0", "1"])
print("".join(rng.choice(alpha) for _ in range(n)))
