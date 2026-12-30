import sys
from bisect import bisect_left

# Проверяем префикс из m действий. Начальный владелец карты известен, если в префиксе её уже
# отдавали (первый отдавший) или выложили в квартете (кто выложил): до этого карта не двигалась.
# Остальные, скрытые, карты весь префикс лежат у начального владельца. Проходим действия, зная,
# где лежат известные карты: «нет» про известную карту, которая у отвечающего, — жульничество, про
# скрытую — запрет этому игроку; если у просящего x нет известной карты набора s, нужна скрытая
# карта s у x (требование (x, s)). Раздача скрытых карт есть, если их можно разложить по слотам:
# по слоту «карта набора s для x» на требование и «любая карта для p» на остальные места игрока p
# (8 минус известные карты и требования). Это паросочетание, ищем его Куном. Длиннее префикс —
# больше условий, поэтому первое плохое действие ищем бинарным поиском. O((n + 32³) log n).
lines = sys.stdin.read().split("\n")
n = int(lines[0])
acts = []  # (x, y, c, yes); для квартета y = -1, c — первая карта набора
for l in lines[1:n + 1]:
    a = l.split()
    if a[1] == "Q":
        acts.append((int(a[0]) - 1, -1, 4 * int(a[2]) - 4, False))
    else:
        c = 4 * int(a[3][0]) - 4 + "ABCD".index(a[3][1])
        acts.append((int(a[0]) - 1, int(a[2]) - 1, c, a[4] == "yes"))


def ok(m):
    # Есть ли раздача, при которой первые m действий не нарушают правил.
    own = [-1] * 32  # начальный владелец карты, -1 — скрытая
    for x, y, c, yes in acts[:m]:
        if y < 0:
            for d in range(c, c + 4):
                if own[d] < 0:
                    own[d] = x
        elif yes and own[c] < 0:
            own[c] = y
    pos, ban, need = own[:], [0] * 32, set()  # ban — маска игроков, у которых скрытой карты нет
    for x, y, c, yes in acts[:m]:
        s = c // 4
        if y < 0:
            pos[c:c + 4] = [4] * 4  # выложены
            continue
        if x not in pos[4 * s:4 * s + 4]:
            need.add((x, s))
        if yes:
            pos[c] = x
        elif pos[c] == y:
            return False
        elif pos[c] < 0:
            ban[c] |= 1 << y
    cap = [8 - own.count(p) for p in range(4)]
    for x, _s in need:
        cap[x] -= 1
    if min(cap) < 0:
        return False
    slots = list(need) + [(p, -1) for p in range(4) for _ in range(cap[p])]
    mt = [-1] * len(slots)

    def aug(d, seen):
        # Кун: место для скрытой карты d, при необходимости пересаживаем уже занявшие слоты.
        for j, (p, s) in enumerate(slots):
            if j not in seen and not ban[d] >> p & 1 and s in (-1, d // 4):
                seen.add(j)
                if mt[j] < 0 or aug(mt[j], seen):
                    mt[j] = d
                    return True
        return False

    return all(aug(d, set()) for d in range(32) if own[d] < 0)


m = bisect_left(range(n + 1), True, key=lambda m: not ok(m))
print("yes" if m > n else f"no\n{m}")
