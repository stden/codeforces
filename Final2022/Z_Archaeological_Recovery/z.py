# Конфигурация — вектор из Z_3^k (A, E, I = 0, 1, 2), рычаг v ∈ Z_3^k («+» = 1, «-» = 2) прибавляет v.
# Начало — AA…A (все пирамиды ankh вверх), данное мультимножество — свёртка n распределений δ_0 + δ_v.
# Сначала находим N(x) — число рычагов, равных ±x (N(0) — число нулевых), потом знаки.
# Проекция x → u·x на Z_3: рычаг с u·v = 0 даёт множитель 2, остальные — по δ_0 + δ_1 со сдвигом,
# а у свёртки m штук δ_0 + δ_1 на Z_3 три значения (суммы C(m, j) по j mod 3) отличаются ровно на 1.
# Значит, max − min проекции = 2^(n − m(u)), где m(u) — число рычагов с u·v ≠ 0.
# Сумма T(x) = Σ m(u) по u·x = 0 равна w·(n − N(0)) при x = 0 и w/3·(n − N(0) − N(x)) при x ≠ 0,
# где w = 2·3^(k−1). Отсюда N(0) = n − T(0) / w и N(x) = (T(0) − 3·T(x)) / w.
# Сложность O(9^k · k), при k = 5 около 3·10^5 операций.
import sys

d = sys.stdin.read().split()
n, k, t = int(d[0]), int(d[1]), int(d[2])
K = 3 ** k
dg = [[x // 3 ** j % 3 for j in range(k)] for x in range(K)]
cnt = [0] * K
for i in range(3, 3 + 2 * t, 2):
    cnt[sum("AEI".index(c) * 3 ** j for j, c in enumerate(d[i]))] = int(d[i + 1])
dot = [[sum(a * b for a, b in zip(dg[u], dg[x])) % 3 for x in range(K)] for u in range(K)]
m = []
for u in range(K):
    p = [0, 0, 0]
    for x in range(K):
        p[dot[u][x]] += cnt[x]
    m.append(n + 1 - (max(p) - min(p)).bit_length())
T = [sum(m[u] for u in range(K) if dot[u][x] == 0) for x in range(K)]
w = 2 * 3 ** (k - 1)
add = [[sum((a + b) % 3 * 3 ** j for j, (a, b) in enumerate(zip(dg[x], dg[y]))) for y in range(K)]
       for x in range(K)]
neg = [add[0].index(0)] + [sum((3 - c) % 3 * 3 ** j for j, c in enumerate(dg[x])) for x in range(1, K)]
num = {0: n - T[0] // w}  # представитель класса ±x (первая ненулевая цифра «+») -> число рычагов
for x in range(1, K):
    if dg[x][next(j for j in range(k) if dg[x][j])] == 1:
        num[x] = (T[0] - 3 * T[x]) // w
# Знаки. Рычаги «+x» дают от AA…A мультимножество M. Развернуть f рычагов класса x в «−x» — значит
# сдвинуть всё мультимножество на −f·x ({0, −x} = −x + {0, x}). Поэтому ищем сдвиг s, при котором
# M + s совпадает с данным, и развороты f_x ≤ min(N(x), 2) с суммой f_x·x = −s (перебор достижимых сумм).
M = [1] + [0] * (K - 1)
for x, c in num.items():
    for _ in range(c):
        M = [M[y] + M[add[y][neg[x]]] for y in range(K)]
reach = {0: {}}  # сумма f_x·x -> развороты {x: f_x}
for x, c in num.items():
    for s, fl in list(reach.items()):
        for f in range(1, min(c, 2) + 1):
            reach.setdefault(add[s][x] if f == 1 else add[add[s][x]][x], {**fl, x: f})
fl = next(reach[neg[s]] for s in range(K)
          if neg[s] in reach and all(M[y] == cnt[add[y][s]] for y in range(K)))
ans = []
for x, c in num.items():
    s = "".join("0+-"[q] for q in dg[x])
    ans += [s.translate(str.maketrans("+-", "-+"))] * fl.get(x, 0) + [s] * (c - fl.get(x, 0))
print("\n".join(ans))
