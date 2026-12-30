from fractions import Fraction

# Эталон: кладём круги слева направо вплотную — центр k-го круга в (k − 1/2)·y — и считаем,
# сколько их помещается целиком: k·y ≤ x. Точные дроби.
x, y = map(Fraction, input().split())
k = 0
while (k + 1) * y <= x:
    k += 1
print(k)
