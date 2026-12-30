"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py.

Отличия от шаблона AGENTS.md: верных расписаний бывает несколько, поэтому check() проверяет формат
ответа и сравнивает его стоимость со стоимостью ответа brute.py. brute.py перебирает C(52, 4)
расписаний (около 0.4 с), поэтому стресс-тестов 200, а не 1000.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Без аргумента проверяется итоговое решение (каталог A_Название -> a.py), с аргументом — вариант: python3 check.py v1
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
SOLUTION = HERE / f"{NAME}.py"
BRUTE = HERE / "brute.py"
GEN = HERE / "gen.py"
TIMEOUT = 10  # секунд, защита от зависаний
STRESS_TESTS = 200


def run(script, args=(), stdin=""):
    try:
        proc = subprocess.run(
            [sys.executable, str(script), *args],
            input=stdin, capture_output=True, text=True, timeout=TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        sys.exit(f"{script.name}: таймаут {TIMEOUT} с")
    if proc.returncode != 0:
        sys.exit(f"{script.name}: ошибка выполнения\n{proc.stderr}")
    return proc.stdout


def cost(cur, nxt):
    # Плата в 52-х долях по определению; недели следующего года сдвинуты на 52.
    vac = cur + [w + 52 for w in nxt]
    total = 0
    for w in nxt:
        if w - 1 in nxt:
            continue
        ln = 1
        while w + ln in nxt:
            ln += 1
        a = w + 52
        total += ln * (52 - sum(a - 52 <= v < a for v in vac))
    return total


def check(test, expected, actual, label):
    # Ответ — 4 недели по возрастанию в 1..52 с той же стоимостью, что у эталона.
    cur = list(map(int, test.split()))
    try:
        nxt = list(map(int, actual.split()))
    except ValueError:
        nxt = []
    ok = len(nxt) == 4 and nxt == sorted(set(nxt)) and 1 <= nxt[0] and nxt[-1] <= 52
    if not ok or cost(cur, nxt) != cost(cur, list(map(int, expected.split()))):
        sys.exit(
            f"WA на {label}\nвход:\n{test.rstrip()}\n"
            f"ожидалось (одно из верных):\n{expected.rstrip()}\nполучено:\n{actual.rstrip()}"
        )


def main():
    samples = sorted(HERE.glob("[0-9][0-9]"))
    if not samples:
        sys.exit("нет тестов NN и NN.a в каталоге задачи")
    for path in samples:
        test = path.read_text()
        expected = path.with_name(path.name + ".a").read_text()
        check(test, expected, run(SOLUTION, stdin=test), f"тесте {path.name}")
    print(f"тесты из условия: {len(samples)} OK")
    for seed in range(STRESS_TESTS):
        test = run(GEN, args=[str(seed)])
        if not test.strip():
            sys.exit(f"gen.py: пустой вывод на seed={seed}")
        check(test, run(BRUTE, stdin=test), run(SOLUTION, stdin=test), f"seed={seed}")
    print(f"стресс-тест: {STRESS_TESTS} тестов OK")


if __name__ == "__main__":
    main()
