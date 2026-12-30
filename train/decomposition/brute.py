import sys

# Эталон: между N единицами есть N - 1 мест, в каждое ставим «+» или нет — получаем
# все упорядоченные разложения. Слагаемые каждого сортируем по убыванию, повторы
# убирает множество, а строки упорядочиваем сортировкой кортежей по убыванию.
n = int(sys.stdin.read())
seen = set()
for mask in range(1 << (n - 1)):
    parts, cur = [], 1
    for i in range(n - 1):
        if mask >> i & 1:
            parts.append(cur)
            cur = 1
        else:
            cur += 1
    parts.append(cur)
    seen.add(tuple(sorted(parts, reverse=True)))
for p in sorted(seen, reverse=True):
    print(n, "=", " + ".join(map(str, p)))
