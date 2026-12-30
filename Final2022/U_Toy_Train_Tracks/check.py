"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py.

Отличия от шаблона AGENTS.md: петель максимальной длины бывает много, поэтому check() не сравнивает
строки, а работает как валидатор. Ответ проходит по клеткам сетки (буква поворачивает, затем шаг)
и должен вернуться в начальную клетку с исходным направлением, не заходя ни в одну клетку дважды;
прямых в нём не больше s, поворотов не больше c, а длина равна длине петли из NN.a или от brute.py.
Тем же валидатором проверяется и сам эталон.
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
STRESS_TESTS = 1000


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


def loop_error(test, out):
    # Причина, по которой out — не петля из деталей теста, или None. O(длина петли).
    s, c = map(int, test.split())
    tokens = out.split()
    if len(tokens) != 1 or set(tokens[0]) - set("SLR"):
        return "нужна одна строка из букв S, L, R"
    loop = tokens[0]
    if loop.count("S") > s or len(loop) - loop.count("S") > c:
        return "деталей больше, чем есть"
    x, y, dx, dy, seen = 0, 0, 1, 0, set()
    for ch in loop:
        if (x, y) in seen:
            return f"петля дважды проходит клетку ({x}, {y})"
        seen.add((x, y))
        if ch == "L":
            dx, dy = -dy, dx
        elif ch == "R":
            dx, dy = dy, -dx
        x, y = x + dx, y + dy
    if (x, y, dx, dy) != (0, 0, 1, 0):
        return "петля не замкнута"
    return None


def check(test, expected, actual, label):
    bad = loop_error(test, expected)
    err = f"эталон неверен: {bad}" if bad else loop_error(test, actual)
    if not err and len(actual.strip()) != len(expected.strip()):
        err = "длина не максимальна"
    if err:
        sys.exit(
            f"WA на {label}: {err}\nвход:\n{test.rstrip()}\n"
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
