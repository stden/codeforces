import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: N от 3 до 12. В половине тестов проценты взяты из настоящего раунда
# с k командами (ответ бывает маленьким), в остальных — случайные от 0 до 100.
# brute.py решает любой такой тест за миллисекунды.
n = rng.randint(3, 12)
k = rng.randint(1, 100)
if rng.random() < 0.5:
    p = [(200 * rng.randint(0, k) + k) // (2 * k) for _ in range(n)]
else:
    p = [rng.randint(0, 100) for _ in range(n)]
print(n)
print(*p)
