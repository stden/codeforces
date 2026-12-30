import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: до 10 строк по одному числу от 0 до 10^18; верхняя граница
# случайная, чтобы попадались и 0, и маленькие числа, и 18-значные.
for _ in range(rng.randint(1, 10)):
    print(rng.randint(0, rng.choice([3, 300, 10 ** 18])))
