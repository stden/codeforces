import random
import sys

rng = random.Random(int(sys.argv[1]))
# Поле N×M до 8×8. Вторая строка: начальная клетка цели, режим ходов и seed.
# rand — случайный допустимый ход; ud — цель ходит вверх-вниз (или влево-вправо), чтобы прямоугольник
# возможных начальных клеток сужался медленно и сканирований было больше.
n, m = rng.randint(1, 8), rng.randint(1, 8)
if n * m == 1:
    n = 2
print(n, m)
print(rng.randint(1, n), rng.randint(1, m), rng.choice(["rand", "ud"]), rng.randint(0, 10 ** 6))
