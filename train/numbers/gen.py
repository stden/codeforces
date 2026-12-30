import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: A = g * x, B = g * y от 1 до 100; при g > 1 решения нет и ответ «0 0».
g = rng.choice((1, 1, rng.randint(2, 10)))
print(g * rng.randint(1, 100 // g), g * rng.randint(1, 100 // g))
