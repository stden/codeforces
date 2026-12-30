import random
import sys

rng = random.Random(int(sys.argv[1]))
# y с 1–4 знаками после точки; x часто ровно k·y (как в примерах), иногда чуть больше или меньше.
# Числа печатаем без лишних нулей, целые — без точки.
d = rng.randint(1, 4)
y = rng.randint(1, 10 ** d) * 10 ** (4 - d)  # в десятитысячных
x = y * rng.randint(0, 30) + rng.choice([0, 0, 1, -1, rng.randint(0, y)])
x = max(x, 1)


def fmt(v):
    s = f"{v // 10000}.{v % 10000:04d}".rstrip("0").rstrip(".")
    return s


print(fmt(x), fmt(y))
