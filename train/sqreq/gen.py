import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: коэффициенты — целые числа в тысячных (не больше 3 знаков после точки).
# Треть тестов с D = 0: a = k*m^2, b = 2*k*m*n, c = k*n^2; в остальных коэффициенты
# случайные и часто нулевые, чтобы попадались случаи a = 0, b = 0, c = 0.
unit = rng.choice([1, 10, 100, 1000])  # 1000 — целые коэффициенты
if rng.randint(0, 2) == 0:
    k, m, n = rng.randint(1, 5), rng.randint(1, 5), rng.randint(-5, 5)
    coef = [k * m * m, 2 * k * m * n, k * n * n]
    if rng.randint(0, 1):
        coef = [-x for x in coef]
else:
    coef = [rng.choice([0, rng.randint(-5, 5), rng.randint(-5000, 5000)]) for _ in range(3)]
print(*(f"{x * unit / 1000:.3f}".rstrip("0").rstrip(".") for x in coef))
