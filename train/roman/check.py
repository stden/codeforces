"""Проверка решения: тесты NN и NN.a, стресс-тест. Чекер задачи принимает любую допустимую
запись числа (например, 99 = XCIX и 99 = IC), поэтому ответ проверяет валидатор по правилам чекера."""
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
VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
BAD = ["IIII", "XXXX", "CCCC", "MMMM", "VIV", "LXL", "DCD", "VV", "LL", "DD"]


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


def value(s):
    # Цифра вычитается, если она меньше следующей за ней, иначе прибавляется.
    return sum(-VAL[c] if VAL[c] < VAL[d] else VAL[c] for c, d in zip(s, s[1:])) + VAL[s[-1]]


def valid(test, actual):
    # Ответ верен, если для каждого N выведена запись из цифр IVXLCDM без четырёх
    # одинаковых цифр подряд и без VIV, LXL, DCD, VV, LL, DD, и она равна N.
    nums = test.split()[1:]
    out = actual.split()
    if len(out) != len(nums):
        return False
    for n, s in zip(nums, out):
        if any(c not in VAL for c in s) or any(b in s for b in BAD) or value(s) != int(n):
            return False
    return True


def check(test, actual, label):
    if not valid(test, actual):
        sys.exit(f"WA на {label}\nвход:\n{test.rstrip()}\nполучено:\n{actual.rstrip()}")


def main():
    samples = sorted(HERE.glob("[0-9][0-9]"))
    if not samples:
        sys.exit("нет тестов NN и NN.a в каталоге задачи")
    for path in samples:
        test = path.read_text()
        check(test, run(SOLUTION, stdin=test), f"тесте {path.name}")
        check(test, path.with_name(path.name + ".a").read_text(), f"ответе {path.name}.a")
    print(f"тесты из условия: {len(samples)} OK")
    for seed in range(STRESS_TESTS):
        test = run(GEN, args=[str(seed)])
        if not test.strip():
            sys.exit(f"gen.py: пустой вывод на seed={seed}")
        check(test, run(SOLUTION, stdin=test), f"seed={seed}")
        check(test, run(BRUTE, stdin=test), f"seed={seed} (brute.py)")
    print(f"стресс-тест: {STRESS_TESTS} тестов OK")


if __name__ == "__main__":
    main()
