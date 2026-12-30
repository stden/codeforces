import random
import sys

rng = random.Random(int(sys.argv[1]))
# Один вход: дерево бора из n <= 7 узлов, все строки различны, k строк из S.
n = rng.randint(1, 7)
parent = []
used = {}
nodes = []
for i in range(1, n + 1):
    while True:
        p = rng.randint(0, i - 1)
        c = rng.choice("abc")
        if (p, c) not in used:
            used[(p, c)] = True
            break
    parent.append((p, c))
print(n)
for p, c in parent:
    print(p, c)
k = rng.randint(1, n)
print(k)
print(*rng.sample(range(1, n + 1), k))
