import sys
from bisect import bisect_left, bisect_right, insort

# Итоговое решение: жадность. Подробно и с доказательством — sol.md,
# раздел «Быстрое решение: жадность».
# 1. Большее число — сначала более длинное. Поэтому все токены короче d (d — K-я по возрастанию
#    длина) удаляются обязательно, а оставшиеся r удалений выбираются только среди токенов
#    длины ровно d («кандидатов»).
# 2. Длина ответа теперь одна и та же, нужен лексикографический максимум. Удалить кандидата p
#    из текущей строки t выгодно, если t[p:] < t[p+d:]. Жадность: r раз удаляем первого
#    выгодного кандидата, а если выгодных нет — последнего.
# 3. Кандидатов просматриваем слева направо, оставленных кладём в стек kept. Выгодные кандидаты
#    в стеке — всегда его верхушка, и удаление любого из них даёт одну и ту же строку,
#    поэтому достаточно проверять вершину.
# Время O(L + N log L + r²·(d + log L)), память O(L), L ≤ 10^6 — длина s;
# на худших тестах около 0.1 с.
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
toks = data[2:2 + n]

d = sorted(len(x) for x in toks)[k - 1]
r = k - sum(len(x) < d for x in toks)
seq = [x for x in toks if len(x) >= d]
s = "".join(seq)
L = len(s)
starts = []  # начала кандидатов в s
pos = 0
for x in seq:
    if len(x) == d:
        starts.append(pos)
    pos += len(x)
mm = [y for y, (a, b) in enumerate(zip(s, s[d:])) if a != b]  # позиции, где s[y] != s[y + d]
gaps = []  # начала удалённых кандидатов, по возрастанию
kept = []  # стек оставленных кандидатов


def better(p):
    # Выгодно ли удалить кандидата p из текущей строки t (s без блоков из gaps):
    # первое несовпадение t[x] != t[x + d] при x >= p должно идти вверх.
    # Позиции p и x — в s, а t[x + d] — символ, который стоит в t на d правее x.
    lo = p  # отсюда ищем несовпадение
    gi = bisect_right(gaps, p)  # первый удалённый блок правее p
    while True:
        g = gaps[gi] if gi < len(gaps) else L + d  # начало этого блока или «за концом»
        i = bisect_left(mm, lo)
        if i < len(mm) and mm[i] < g - d:  # левее g - d сдвиг на d блоков не задевает
            y = mm[i]
            return s[y] < s[y + d]
        if gi == len(gaps):
            return False  # несовпадений нет: t[p+d:] — начало t[p:]
        for x in range(max(lo, g - d), g):  # окно перед блоком: сдвиг перепрыгивает блоки
            q = x + d
            j = gi
            while j < len(gaps) and gaps[j] <= q:
                q += d
                j += 1
            if q >= L:
                return False
            if s[x] != s[q]:
                return s[x] < s[q]
        lo = g + d  # блок [g, g + d) удалён, ищем дальше за ним
        gi += 1


def pop_better():
    # Пока удалений не хватает и вершину стека выгодно удалить — удаляем её.
    while len(gaps) < r and kept and better(kept[-1]):
        insort(gaps, kept.pop())


for p in starts:
    kept.append(p)
    pop_better()
while len(gaps) < r:
    insort(gaps, kept.pop())  # выгодных удалений нет — удаляем последнего кандидата
    pop_better()

ans = []
prev = 0
for g in gaps:
    ans.append(s[prev:g])
    prev = g + d
ans.append(s[prev:])
print("".join(ans))
