"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py.

Отличие от шаблона AGENTS.md: ответ — два вещественных числа, каждое сравниваем
с абсолютной ошибкой EPS, как требует условие.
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
EPS = 1e-6  # допустимая абсолютная ошибка из условия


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


def check(test, expected, actual, label):
    # Столько же чисел, каждое с абсолютной ошибкой не больше EPS; zip(strict=True) и float()
    # бросают ValueError, если чисел разное количество или токен не число.
    try:
        pairs = zip(expected.split(), actual.split(), strict=True)
        ok = all(abs(float(e) - float(v)) <= EPS for e, v in pairs)
    except ValueError:
        ok = False
    if not ok:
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
