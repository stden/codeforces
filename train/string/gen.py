import random
import sys

rng = random.Random(int(sys.argv[1]))
# Одна строка длиной до 20 из букв, цифр, знаков и пробелов: пробелы бывают подряд,
# в начале и в конце. Хотя бы один символ не пробел, иначе check.py сочтёт тест пустым.
s = "".join(rng.choice("abcXYZ019.,!?%-    ") for _ in range(rng.randint(1, 20)))
if not s.strip():
    s += "x"
print(s)
