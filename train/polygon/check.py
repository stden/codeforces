"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест против brute.py.

Отличие от шаблона: в задаче файловый ввод-вывод. Решение читает TASK.in и пишет
TASK.out (TASK — имя каталога задачи), поэтому run_files() запускает его во временном
каталоге. brute.py и gen.py, как обычно, работают со stdin и stdout.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Без аргумента проверяется итоговое решение (каталог A_Название -> a.py), с аргументом — вариант: python3 check.py v1
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
SOLUTION = HERE / f"{NAME}.py"
BRUTE = HERE / "brute.py"
GEN = HERE / "gen.py"
TASK = HERE.name  # файлы задачи: TASK.in и TASK.out
TIMEOUT = 10  # секунд, защита от зависаний
STRESS_TESTS = 1000


def run(script, args=(), stdin="", cwd=None):
    try:
        proc = subprocess.run(
            [sys.executable, str(script), *args],
            input=stdin, capture_output=True, text=True, timeout=TIMEOUT, cwd=cwd,
        )
    except subprocess.TimeoutExpired:
        sys.exit(f"{script.name}: таймаут {TIMEOUT} с")
    if proc.returncode != 0:
        sys.exit(f"{script.name}: ошибка выполнения\n{proc.stderr}")
    return proc.stdout


def run_files(script, test):
    # Кладём тест в TASK.in во временном каталоге, запускаем решение там и читаем TASK.out.
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, f"{TASK}.in").write_text(test)
        run(script, cwd=tmp)
        out = Path(tmp, f"{TASK}.out")
        return out.read_text() if out.exists() else ""


def check(test, expected, actual, label):
    # Сравнение по токенам.
    if expected.split() != actual.split():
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
        check(test, expected, run_files(SOLUTION, test), f"тесте {path.name}")
    print(f"тесты из условия: {len(samples)} OK")
    for seed in range(STRESS_TESTS):
        test = run(GEN, args=[str(seed)])
        if not test.strip():
            sys.exit(f"gen.py: пустой вывод на seed={seed}")
        check(test, run(BRUTE, stdin=test), run_files(SOLUTION, test), f"seed={seed}")
    print(f"стресс-тест: {STRESS_TESTS} тестов OK")


if __name__ == "__main__":
    main()
