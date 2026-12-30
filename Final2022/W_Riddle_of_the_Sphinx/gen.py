import random
import sys

rng = random.Random(int(sys.argv[1]))
# Первая строка — загаданные числа ног «la lb lc». Вторая — «k v»: k-й ответ сфинкса (1..5) ложный
# и равен v; k = 0 — сфинкс не лжёт. Если v совпадёт с правдой, лжи просто нет — это тоже допустимо.
# Обычно ноги до 3333: тогда ответ на любой вопрос (коэффициенты до 10) не больше 10^5. Иногда одна нога
# большая, до 10^5, остальные нули; если правдивый ответ на вопрос решения превысит 10^5, такие ноги
# с этими вопросами невозможны, и check.py пропустит тест.
top = rng.choice([1, 5, 30, 1000, 3333])
legs = [rng.randint(0, top) for _ in range(3)]
if rng.random() < 0.2:
    legs = [0, 0, 0]
    legs[rng.randrange(3)] = rng.choice([10 ** 5, 50000, 33333, rng.randint(0, 10 ** 5)])
k = rng.randint(0, 5)
v = rng.choice([0, 10 ** 5, rng.randint(0, 30), rng.randint(0, 10 ** 5), max(0, sum(legs) - 1)])
if k == 0:
    v = 0
print(*legs)
print(k, v)
