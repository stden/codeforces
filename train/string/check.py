"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py.

Отличие от шаблона: ответы сравниваются по строкам, а не по токенам. Пробелы внутри
и в начале строки — часть ответа ("a  b" -> "b  a"), а при сравнении токенов они
теряются. Как и проверяющая программа задачи, игнорируем только пробелы в конце строк
и пустые строки в конце вывода.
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


def lines(text):
    # Строки вывода без пробелов в конце и без пустых строк в конце.
    return [s.rstrip() for s in text.rstrip().split("\n")]


def check(test, expected, actual, label):
    # Сравнение по строкам.
    if lines(expected) != lines(actual):
        sys.exit(
            f"WA на {label}\nвход:\n{test.rstrip()}\n"
            f"ожидалось:\n{expected.rstrip()}\nполучено:\n{actual.rstrip()}"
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
