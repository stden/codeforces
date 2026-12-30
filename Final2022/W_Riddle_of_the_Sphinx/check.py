"""Проверка интерактивного решения: check.py — интерактор (сфинкс) вместо brute.py.

Шаблон AGENTS.md интерактивные задачи не покрывает, поэтому, как в K_KMC_Attacks, check.py сам играет
сфинкса: читает пять вопросов «a b c» (проверяет 0 <= a, b, c <= 10), отвечает на них, солгав не больше
одного раза, и проверяет итоговую строку «la lb lc». brute.py не нужен: верный ответ интерактор знает
сам — это загаданные ноги, а у адаптивного лжеца — единственная тройка, согласная с его ответами.

Тесты из условия. Вопросы в примерах — только пример: решение вправе спрашивать другое, а ответы из NN
к другим вопросам не подходят (сфинксу пришлось бы солгать больше одного раза). Поэтому из примера
берём мир: ноги — последняя строка NN.a, ложь — тот ответ из NN, который не сходится со своим вопросом
из NN.a (его номер и значение). В этом мире сфинкс отвечает на вопросы решения, а проверяется только
итоговая строка: вопросы решения с NN.a не сравниваются. Если решение спросит то же, что в примере, оно
получит ровно ответы из NN.

Случайные тесты (gen.py): ноги «la lb lc» и «k v» — k-й ответ (1..5) ложный и равен v, k = 0 — без лжи.
Если правдивый ответ на вопрос решения больше 10^5, такие ноги с этими вопросами невозможны: тест
пропускается и попадает в счётчик пропусков.

Адаптивный лжец: сфинкс ничего не загадывает заранее. Он держит все миры «ноги из небольшого куба,
солгал ли уже» и на каждый вопрос, уже видя его, выбирает ответ, после которого остаётся больше всего
разных троек ног; ложь он тратит, когда ему это выгодно. В конце ответ решения должен быть единственной
оставшейся тройкой, иначе сфинкс назовёт другую.

Запуск: python3 check.py — w.py; python3 check.py v1 — v1.py; python3 check.py w.rs — w.rs, собранный
rustc -O во временный каталог.
"""
import random
import subprocess
import sys
import tempfile
import threading
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = sys.argv[1] if len(sys.argv) > 1 else HERE.name.split("_")[0].lower()
GEN = HERE / "gen.py"
TIMEOUT = 10  # секунд, защита от зависаний
STRESS_TESTS = 1000
LIAR_TESTS = 500
ROUNDS = 5
MAX_COEF = 10
MAX_ANSWER = 10 ** 5
CUBE_SIDE = 7  # миры адаптивного лжеца: ноги из куба со стороной до 7
CUBE_BASE = 3000  # угол куба; 10 · 3 · (3000 + 6) <= 10^5, так что любой его ответ в пределах


def dot(q, legs):
    return sum(a * b for a, b in zip(q, legs))


def fail(label, msg, log):
    dialog = "\n".join(f"{' '.join(map(str, q))} -> {r}" for q, r in log)
    sys.exit(f"WA на {label}: {msg}\nвопросы и ответы:\n{dialog}")


def read_triple(proc):
    try:
        a, b, c = map(int, proc.stdout.readline().split())
    except ValueError:
        return None
    return a, b, c


def talk(proc, sphinx, label, log):
    """Пять раундов и итоговая строка. None — тест пропущен (сфинкс не может ответить)."""
    for i in range(ROUNDS):
        q = read_triple(proc)
        if q is None or not all(0 <= a <= MAX_COEF for a in q):
            fail(label, f"вопрос {i + 1}: нужны три целых от 0 до {MAX_COEF} (или таймаут)", log)
        r = sphinx(i, q)
        if r is None:
            return None
        log.append((q, r))
        proc.stdin.write(f"{r}\n")
        proc.stdin.flush()
    legs = read_triple(proc)
    if legs is None or min(legs) < 0:
        fail(label, "итог: нужны три неотрицательных целых (или таймаут)", log)
    if proc.stdout.readline():
        fail(label, "вывод после итоговой строки", log)
    if proc.wait() != 0:
        fail(label, f"код возврата {proc.returncode}", log)
    return legs


def interact(cmd, sphinx, label):
    """Запускает решение и разговаривает с ним. Возвращает (итог решения или None, диалог)."""
    log = []
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        timer = threading.Timer(TIMEOUT, proc.kill)
        timer.start()
        try:
            return talk(proc, sphinx, label, log), log
        except BrokenPipeError:
            fail(label, "решение завершилось раньше времени", log)
        finally:
            timer.cancel()
            proc.kill()


def world(legs, k, v):
    """Сфинкс с загаданными ногами: k-й ответ (с единицы) — ложь v, k = 0 — без лжи.
    None — правдивый ответ больше 10^5: такие ноги с этим вопросом невозможны."""
    def answer(i, q):
        if i + 1 == k:
            return v
        r = dot(q, legs)
        return r if r <= MAX_ANSWER else None
    return answer


def check_world(cmd, legs, k, v, label):
    """Проверяет решение в мире world(legs, k, v). True — проверено, False — тест пропущен."""
    got, log = interact(cmd, world(legs, k, v), label)
    if got is not None and got != legs:
        fail(label, f"ответ {got}, загадано {legs}", log)
    return got is not None


def sample_world(path):
    """Мир примера: ноги — последняя строка NN.a, ложь — ответ из NN, не сходящийся со своим вопросом."""
    ans = [int(s) for s in path.read_text().split()]
    lines = path.with_name(path.name + ".a").read_text().splitlines()
    rows = [tuple(map(int, s.split())) for s in lines if s.strip()]
    legs = rows[ROUNDS]
    lies = [(i + 1, r) for i, (q, r) in enumerate(zip(rows[:ROUNDS], ans)) if dot(q, legs) != r]
    k, v = lies[0] if lies else (0, 0)
    return legs, k, v


def liar(rng):
    """Адаптивный сфинкс. Возвращает функцию ответа и миры {ноги: уже солгал}, которые она сужает."""
    base = [rng.choice([0, rng.randint(0, CUBE_BASE)]) for _ in range(3)]
    side = rng.randint(1, CUBE_SIDE)
    worlds = dict.fromkeys(product(*(range(b, b + side) for b in base)), False)

    def answer(i, q):
        vals = {legs: dot(q, legs) for legs in worlds}
        honest = sum(not lied for lied in worlds.values())
        hit = Counter(vals.values())
        hit_honest = Counter(vals[legs] for legs, lied in worlds.items() if not lied)
        # После ответа r остаются тройки со значением r и честные тройки, которые здесь солгут.
        left = {r: hit[r] + honest - hit_honest[r] for r in hit}
        best = max(left.values())
        r = rng.choice([r for r, n in left.items() if n == best])
        kept = {legs: lied or vals[legs] != r
                for legs, lied in worlds.items() if not lied or vals[legs] == r}
        worlds.clear()
        worlds.update(kept)
        return r
    return answer, worlds


def check_random(cmd, seed):
    """Случайный тест из gen.py. True — проверено, False — тест пропущен."""
    test = subprocess.run([sys.executable, str(GEN), str(seed)], capture_output=True, text=True).stdout
    la, lb, lc, k, v = map(int, test.split())
    return check_world(cmd, (la, lb, lc), k, v, f"seed={seed} ({' '.join(test.split())})")


def check_liar(cmd, seed):
    answer, worlds = liar(random.Random(seed))
    label = f"адаптивном тесте seed={seed}"
    got, log = interact(cmd, answer, label)
    if set(worlds) != {got}:
        other = next(legs for legs in worlds if legs != got)
        fail(label, f"ответ {got}, но сфинкс мог загадать {other}", log)


def solution_cmd(tmp):
    """Команда запуска: <NAME>.py через python3 или <NAME>.rs, собранный rustc в каталог tmp."""
    if not NAME.endswith(".rs"):
        return [sys.executable, str(HERE / f"{NAME}.py")]
    exe = tmp / "solution"
    if subprocess.run(["rustc", "-O", "--edition", "2021", "-o", str(exe), str(HERE / NAME)]).returncode:
        sys.exit(f"{NAME}: ошибка сборки")
    return [str(exe)]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        cmd = solution_cmd(Path(tmp))
        samples = sorted(HERE.glob("[0-9][0-9]"))
        for path in samples:
            if not check_world(cmd, *sample_world(path), f"тесте {path.name}"):
                sys.exit(f"тест {path.name}: правдивый ответ на вопрос решения больше 10^5")
        print(f"тесты из условия: {len(samples)} OK")
        done = sum(check_random(cmd, seed) for seed in range(STRESS_TESTS))
        print(f"стресс-тест: {done} тестов OK, пропущено {STRESS_TESTS - done} (правдивый ответ > 10^5)")
        for seed in range(LIAR_TESTS):
            check_liar(cmd, seed)
        print(f"адаптивный лжец: {LIAR_TESTS} тестов OK")


if __name__ == "__main__":
    main()
