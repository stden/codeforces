import sys

# Эталон по определению: для каждого запроса просматриваем всю последовательность.
data = sys.stdin.read().split()
n = int(data[0])
a = [int(x) for x in data[2:2 + n]]
for x in data[2 + n:]:
    found = False
    for y in a:
        if y == int(x):
            found = True
    print("YES" if found else "NO")
