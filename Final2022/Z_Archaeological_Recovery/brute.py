import sys
from collections import Counter
from itertools import combinations_with_replacement, product

# Эталон: перебираем все неупорядоченные наборы из n рычагов (у каждого 3^k вариантов), строим все 2^n
# конфигураций от начала AA…A (все пирамиды ankh вверх, как на рисунке Z.1) и сравниваем мультимножества.
# Для маленьких n и k.
d = sys.stdin.read().split()
n, k, t = int(d[0]), int(d[1]), int(d[2])
want = Counter({d[i]: int(d[i + 1]) for i in range(3, 3 + 2 * t, 2)})


def turn(c, v):
    # Конфигурация c после рычага v: «+» сдвигает A → E → I → A, «-» — обратно.
    return "".join("AEI"[("AEI".index(a) + "0+-".index(b)) % 3] for a, b in zip(c, v))


for lev in combinations_with_replacement(["".join(v) for v in product("0+-", repeat=k)], n):
    cfg = ["A" * k]
    for v in lev:
        cfg += [turn(c, v) for c in cfg]
    if Counter(cfg) == want:
        print("\n".join(lev))
        sys.exit()
