"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py (вещественные ответы)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
SOLUTION = HERE / f"{NAME}.py"
BRUTE = HERE / "brute.py"
GEN = HERE / "gen.py"
TIMEOUT = 10
STRESS_TESTS = 300


def run(script, args=(), stdin=""):
    try:
        proc = subprocess.run([sys.executable, str(script), *args], input=stdin,
                              capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        sys.exit(f"{script.name}: таймаут {TIMEOUT} с")
    if proc.returncode != 0:
        sys.exit(f"{script.name}: ошибка выполнения\n{proc.stderr}")
    return proc.stdout


def check(test, expected, actual, label, tol):
    x, y = float(actual.split()[0]), float(expected.split()[0])
    if abs(x - y) > tol * max(1.0, abs(y)):
        sys.exit(f"WA на {label}\nвход:\n{test.rstrip()}\nожидалось: {y}\nполучено: {x}")


def main():
    samples = sorted(HERE.glob("[0-9][0-9]"))
    if not samples:
        sys.exit("нет тестов NN и NN.a в каталоге задачи")
    for path in samples:
        test = path.read_text()
        expected = path.with_name(path.name + ".a").read_text()
        check(test, expected, run(SOLUTION, stdin=test), f"тесте {path.name}", 1e-6)
    print(f"тесты из условия: {len(samples)} OK")
    for seed in range(STRESS_TESTS):
        test = run(GEN, args=[str(seed)])
        check(test, run(BRUTE, stdin=test), run(SOLUTION, stdin=test), f"seed={seed}", 1e-4)
    print(f"стресс-тест: {STRESS_TESTS} тестов OK")


if __name__ == "__main__":
    main()
