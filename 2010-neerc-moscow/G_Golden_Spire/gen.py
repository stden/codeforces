import random
import sys

rng = random.Random(int(sys.argv[1]))
# M от 1 до 6 колоний на разных высотах до 30 футов, скорости до 3 дюймов в час (бывает 0).
# Высоты и скорости с одним знаком после точки, чтобы сферы часто пересекались и вкладывались.
m = rng.randint(1, 6)
hs = rng.sample(range(0, 301), m)
print(m)
for h in hs:
    print(h / 10, rng.choice([0, rng.randint(1, 30)]) / 10)
