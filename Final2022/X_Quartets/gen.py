import random
import sys

rng = random.Random(int(sys.argv[1]))
# Настоящая партия из случайной раздачи, до lim действий. Игрок выкладывает полные наборы (когда
# спросить некого — обязательно) или просит карту набора, который у него есть, у случайного
# игрока с картами (с вероятностью smart — у того, у кого она лежит). С вероятностью cheat
# просящий берёт набор, которого у него нет, а спрошенный ложно отвечает «нет».
# Остальные правила соблюдаются всегда.
lim = rng.randint(1, rng.choice([5, 30, 150]))
cheat, smart = rng.choice([0, 0.03, 0.1, 0.3]), rng.random()
deck = rng.sample(range(32), 32)
hand = [set(deck[8 * p:8 * p + 8]) for p in range(4)]
out, cur = [], 0
while len(out) < lim:
    h = hand[cur]
    full = [s for s in range(8) if set(range(4 * s, 4 * s + 4)) <= h]
    rest = [p for p in range(4) if p != cur and hand[p]]
    if full and (not rest or rng.random() < 0.5):
        s = rng.choice(full)
        h -= set(range(4 * s, 4 * s + 4))
        out.append(f"{cur + 1} Q {s + 1}")
        if not h:  # игрок выбыл: ход следующему по кругу, у кого есть карты
            nxt = [p % 4 for p in range(cur + 1, cur + 4) if hand[p % 4]]
            if not nxt:
                break
            cur = nxt[0]
        continue
    mine = sorted({c // 4 for c in h})
    other = sorted({c // 4 for p in rest for c in hand[p]} - set(mine))
    s = rng.choice(other) if other and rng.random() < cheat else rng.choice(mine)
    c = 4 * s + rng.randrange(4)
    who = [p for p in rest if c in hand[p]]
    y = who[0] if who and rng.random() < smart else rng.choice(rest)
    act = f"{cur + 1} A {y + 1} {s + 1}{'ABCD'[c % 4]}"
    if c in hand[y] and rng.random() >= cheat:
        hand[y].remove(c)
        h.add(c)
        out.append(act + " yes")
    else:
        out.append(act + " no")
        cur = y
print(len(out))
print("\n".join(out))
