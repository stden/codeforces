"""Проверка интерактивного решения: интерактор вместо brute.py.

Шаблон AGENTS.md интерактивные задачи не покрывает. Здесь check.py сам играет роль интерактора:
отвечает на запросы решения, двигает цель и проверяет правила — запрос внутри поля, клетка ещё
может содержать цель (иначе сканировать запрещено), не больше 50000 сканирований.
Тест: «N M» и «x y режим seed». Для тестов из условия NN.a — ожидаемые запросы решения.
"""
import random
import subprocess
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
SOLUTION = HERE / f"{NAME}.py"
GEN = HERE / "gen.py"
TIMEOUT = 10  # секунд, защита от зависаний
STRESS_TESTS = 1000
LIMIT = 50000
STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def interact(test, label):
    # Возвращает запросы решения. Возможные клетки храним как в решении: прямоугольник начальных
    # клеток минус проверенные начальные клетки, плюс общий сдвиг.
    (n, m), (x, y, mode, seed) = test.split()[:2], test.split()[2:6]
    n, m, x, y, rng = int(n), int(m), int(x), int(y), random.Random(int(seed))
    proc = subprocess.Popen([sys.executable, str(SOLUTION)], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True)
    timer = threading.Timer(TIMEOUT, proc.kill)
    timer.start()
    queries, dx, dy, scanned = [], 0, 0, set()
    box = [1, n, 1, m]
    fail = None
    proc.stdin.write(f"{n} {m}\n")
    proc.stdin.flush()
    while True:
        line = proc.stdout.readline()
        if not line:
            fail = "решение завершилось, не найдя цель"
            break
        queries.append(line.strip())
        try:
            i, j = map(int, line.split())
        except ValueError:
            fail = f"плохой запрос {line!r}"
            break
        a, b = i - dx, j - dy  # начальная клетка, которую проверяет запрос
        if not (1 <= i <= n and 1 <= j <= m and box[0] <= a <= box[1] and box[2] <= b <= box[3]
                and (a, b) not in scanned):
            fail = f"запрос {i} {j} в клетку, где цели быть не может"
            break
        if len(queries) > LIMIT:
            fail = "больше 50000 сканирований"
            break
        if (i, j) == (x, y):
            proc.stdin.write("DETECTED\n")
            proc.stdin.flush()
            if proc.stdout.readline():
                fail = "вывод после DETECTED"
            break
        scanned.add((a, b))
        moves = [d for d, (u, v) in STEP.items() if 1 <= x + u <= n and 1 <= y + v <= m]
        if mode == "ud":  # ходим туда-обратно, пока можно
            back = {"U": "D", "D": "U", "L": "R", "R": "L"}
            prev = getattr(interact, "prev", None)
            d = back[prev] if prev in back and back[prev] in moves else moves[0]
        else:
            d = rng.choice(moves)
        interact.prev = d
        x, y = x + STEP[d][0], y + STEP[d][1]
        dx, dy = dx + STEP[d][0], dy + STEP[d][1]
        box = [max(box[0], 1 - dx), min(box[1], n - dx), max(box[2], 1 - dy), min(box[3], m - dy)]
        proc.stdin.write(d + "\n")
        proc.stdin.flush()
    interact.prev = None
    proc.kill()
    timer.cancel()
    if fail:
        sys.exit(f"WA на {label}: {fail}\nвход:\n{test.rstrip()}")
    return queries


def main():
    samples = sorted(HERE.glob("[0-9][0-9]"))
    for path in samples:
        queries = interact(path.read_text(), f"тесте {path.name}")
        expected = path.with_name(path.name + ".a").read_text().split("\n")
        if queries != [q for q in expected if q]:
            sys.exit(f"WA на тесте {path.name}: запросы {queries}")
    print(f"тесты из условия: {len(samples)} OK")
    for seed in range(STRESS_TESTS):
        test = subprocess.run([sys.executable, str(GEN), str(seed)], capture_output=True, text=True).stdout
        interact(test, f"seed={seed}")
    print(f"стресс-тест: {STRESS_TESTS} тестов OK")


if __name__ == "__main__":
    main()
