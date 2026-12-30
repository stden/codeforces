import sys

s = sys.stdin.read().strip()
# Эталон: строим по определению все ПСПП длиной до 3 * (len(s) + 1) и все их начала.
# Проверяем начала длиной до len(s) + 1: строку и ещё один символ после неё.
# Начало длины m, если его можно продолжить до ПСПП, продолжается не больше чем
# на 2m символов (каждой незакрытой скобке хватит "|)"), поэтому таких ПСПП достаточно.
n = 3 * (len(s) + 1)
good = [set() for _ in range(n + 1)]  # good[k] — все ПСПП длины k
good[0].add("")
for k in range(1, n + 1):
    for i in range(1, k):  # AB из непустых A и B
        for x in good[i]:
            for y in good[k - i]:
                good[k].add(x + y)
    for i in range(k - 2):  # (A|B), длина A равна i
        for x in good[i]:
            for y in good[k - 3 - i]:
                good[k].add("(" + x + "|" + y + ")")
full = set().union(*good)
pref = {t[:j] for t in full for j in range(len(t) + 1)}
ans = f"correct, length = {len(s)}"
for i in range(len(s) + 1):
    t = s[:i]
    ok = [c for c in "(|)" if t + c in pref] + (["END"] if t in full else [])
    found = s[i] if i < len(s) else "END"
    if found not in ok:
        ans = f"at position {i + 1}: expected {' or '.join(ok)}, found {found}"
        break
print(ans)
