import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один тест: строка из "(", "|" и ")" длиной от 1 до 7, чтобы brute.py быстро перебрал
# все ПСПП до длины 21. Берём случайную ПСПП и иногда обрезаем её, портим один символ,
# дописываем лишний символ или заменяем всю строку случайной.


def psp(k):
    # Случайная ПСПП из k троек символов: (A|B) и за ней ещё ПСПП.
    if k == 0:
        return ""
    i = rng.randint(0, k - 1)  # троек внутри скобок
    j = rng.randint(0, i)  # из них в A
    return "(" + psp(j) + "|" + psp(i - j) + ")" + psp(k - 1 - i)


s = psp(rng.randint(1, 2))
kind = rng.randint(0, 3)
if kind == 1:
    s = s[:rng.randint(1, len(s))]
elif kind == 2:
    i = rng.randrange(len(s))
    s = s[:i] + rng.choice("(|)") + s[i + 1:]
elif kind == 3:
    s = "".join(rng.choice("(|)") for _ in range(rng.randint(1, 7)))
if len(s) < 7 and rng.random() < 0.3:
    s += rng.choice("(|)")
print(s)
