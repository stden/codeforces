"""Проверка решения: тесты NN и NN.a из каталога и стресс-тест на тестах gen.py.

Отличия от шаблона AGENTS.md: верных ответов много (любой порядок рычагов, а иногда и разные наборы),
поэтому check() — валидатор, а не сравнение по токенам. Ответ должен состоять из n строк длины k из
символов «+-0», и рычаги от начала AA…A (все пирамиды ankh вверх, как на рисунке Z.1) должны давать
ровно данное мультимножество конфигураций. Число наборов рычагов для каждой конфигурации считается
свёрткой по пространству из 3^k конфигураций (рычаги добавляются по одному, O(n·3^k·k)), а не
перебором 2^n подмножеств, — так валидатор справляется и с n = 40. Через валидатор проходят и ответы NN.a из условия, и ответы brute.py;
brute.py перебирает C(3^k + n − 1, n) наборов рычагов по 2^n конфигураций, поэтому запускается
только там, где это быстро (BRUTE_LIMIT).
"""
import subprocess
import sys
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Без аргумента проверяется итоговое решение (каталог A_Название -> a.py), с аргументом — вариант: python3 check.py v1
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
SOLUTION = HERE / f"{NAME}.py"
BRUTE = HERE / "brute.py"
GEN = HERE / "gen.py"
TIMEOUT = 10  # секунд, защита от зависаний
STRESS_TESTS = 1000
BRUTE_LIMIT = 50000  # наибольшее C(3^k + n − 1, n) · 2^n, при котором запускается brute.py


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


def turn(c, v):
    # Конфигурация c после рычага v: «+» сдвигает A → E → I → A, «-» — обратно.
    return "".join("AEI"[("AEI".index(a) + "0+-".index(b)) % 3] for a, b in zip(c, v))


def produce(lev, k):
    # Сколько подмножеств рычагов даёт каждую конфигурацию, если начать с AA…A.
    cnt = Counter({"A" * k: 1})
    for v in lev:
        nxt = Counter(cnt)
        for c, f in cnt.items():
            nxt[turn(c, v)] += f
        cnt = nxt
    return cnt


def valid(test, actual):
    d = test.split()
    n, k = int(d[0]), int(d[1])
    want = Counter({d[i]: int(d[i + 1]) for i in range(3, len(d), 2)})
    lev = actual.split()
    if len(lev) != n or any(len(v) != k or set(v) - set("+-0") for v in lev):
        return False
    return +produce(lev, k) == want


def check(test, actual, label):
    if not valid(test, actual):
        sys.exit(f"WA на {label}\nвход:\n{test.rstrip()}\nполучено:\n{actual.rstrip()}")


def main():
    samples = sorted(HERE.glob("[0-9][0-9]"))
    if not samples:
        sys.exit("нет тестов NN и NN.a в каталоге задачи")
    for path in samples:
        test = path.read_text()
        check(test, path.with_name(path.name + ".a").read_text(), f"ответе {path.name}.a из условия")
        check(test, run(SOLUTION, stdin=test), f"тесте {path.name}")
    print(f"тесты из условия: {len(samples)} OK")
    brutes = 0
    for seed in range(STRESS_TESTS):
        test = run(GEN, args=[str(seed)])
        if not test.strip():
            sys.exit(f"gen.py: пустой вывод на seed={seed}")
        check(test, run(SOLUTION, stdin=test), f"seed={seed}")
        n, k = map(int, test.split()[:2])
        if comb(3 ** k + n - 1, n) * 2 ** n <= BRUTE_LIMIT:
            check(test, run(BRUTE, stdin=test), f"seed={seed} (ответ brute.py)")
            brutes += 1
    print(f"стресс-тест: {STRESS_TESTS} тестов OK, из них {brutes} проверены и на brute.py")


if __name__ == "__main__":
    main()
