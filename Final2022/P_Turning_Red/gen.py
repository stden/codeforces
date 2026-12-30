import random
import sys

rng = random.Random(int(sys.argv[1]))
# До 6 ламп, каждая не более чем в двух кнопках, в кнопке от 1 лампы. В половине тестов цвета
# получены нажатиями из «все красные» в обратную сторону, чтобы ответ чаще существовал.
l = rng.randint(1, 6)
cap = [rng.choice([1, 2, 2]) for _ in range(l)]  # сколько раз лампа ещё может войти в кнопку
btns = []
for _ in range(rng.randint(0, 2 * l)):
    free = [i for i in range(l) if cap[i]]
    if not free:
        break
    lights = rng.sample(free, rng.randint(1, min(3, len(free))))
    for i in lights:
        cap[i] -= 1
    btns.append(lights)
if rng.random() < 0.5:
    col = [rng.randrange(3) for _ in range(l)]
else:
    col = [0] * l
    for lights in btns:
        x = rng.randrange(3)
        for i in lights:
            col[i] = (col[i] - x) % 3
print(l, len(btns))
print("".join("RGB"[c] for c in col))
for lights in btns:
    print(len(lights), *(i + 1 for i in lights))
