import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: T до 10 чисел от 0 до 10^18; верхняя граница случайная, чтобы
# попадались и 0, и маленькие числа, и 18-значные.
t = rng.randint(1, 10)
print(t)
for _ in range(t):
    print(rng.randint(0, rng.choice([3, 100, 10 ** 18])))
