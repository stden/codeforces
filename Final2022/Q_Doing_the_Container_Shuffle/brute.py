import sys
from itertools import product

# Эталон: перебираем все 2^n раскладки контейнеров по стопкам и для каждой честно симулируем
# погрузку: снимаем с верха стопки контейнера x всё, что над ним, на другую стопку, затем
# берём x. Ответ — среднее число ходов по всем раскладкам. Для маленьких n.
data = sys.stdin.read().split()
n = int(data[0])
order = [int(x) for x in data[1:n + 1]]
total = 0
for sides in product((0, 1), repeat=n):
    st = [[], []]
    for x, sd in zip(range(1, n + 1), sides):
        st[sd].append(x)
    for x in order:
        src, dst = (st[0], st[1]) if x in st[0] else (st[1], st[0])
        while src[-1] != x:
            dst.append(src.pop())
            total += 1
        src.pop()
        total += 1
print(f"{total / 2 ** n:.6f}")
