import sys

data = sys.stdin.read().split()
n = int(data[0])
p = set(map(int, data[1:1 + n]))
# Эталон: для каждого числа команд t перебираем все s от 0 до t
# и округляем 100*s/t по правилу условия.


def pct(s, t):
    # 100*s/t = q + r/t: дробная часть r/t < 1/2 — вниз, иначе вверх.
    q, r = divmod(100 * s, t)
    return q + 1 if 2 * r >= t else q


t = 1
while not p <= {pct(s, t) for s in range(t + 1)}:
    t += 1
print(t)
