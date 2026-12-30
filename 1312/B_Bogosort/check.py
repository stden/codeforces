"""Проверка решения: тесты NN и NN.a, стресс-тест. Ответов несколько, поэтому проверяется валидатор."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Без аргумента проверяется итоговое решение (каталог B_Название -> b.py), с аргументом — вариант: python3 check.py v1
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


def valid(test, actual):
    # Ответ верен, если для каждого набора он перестановка исходного массива
    # и все значения j - b_j различны (для i < j это эквивалентно j - a_j != i - a_i).
    it = iter(map(int, test.split()))
    out = iter(map(int, actual.split()))
    for _ in range(next(it)):
        n = next(it)
        a = [next(it) for _ in range(n)]
        b = [next(out, None) for _ in range(n)]
        if None in b or sorted(a) != sorted(b):
            return False
        if len({j - b[j - 1] for j in range(1, n + 1)}) != n:
            return False
    return next(out, None) is None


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
