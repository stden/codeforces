import random
import sys

rng = random.Random(int(sys.argv[1]))
# Две кости по 1–6 граней со значениями до 2–10 (часто равные грани и грань 1).
# Повторяем, пока одна кость не сильнее другой строго; сильная бывает и первой, и второй.
hi = rng.randint(2, 10)
while True:
    a, b = ([rng.randint(1, hi) for _ in range(rng.randint(1, 6))] for _ in range(2))
    if sum((x > y) - (x < y) for x in a for y in b):
        break
print(len(a), *a)
print(len(b), *b)
