import sys

data = sys.stdin.read().split()
n = int(data[0])
p = list(map(int, data[1:1 + n]))
# Перебираем число команд t от 1, пока каждый процент x не получится как round(100*s/t).
# round(100*s/t) = x  <=>  (2x-1)*t <= 200*s < (2x+1)*t.
# t = 100 подходит всегда (s = x), поэтому O(100 * N).


def ok(t, x):
    s = ((2 * x + 1) * t - 1) // 200  # наибольшее s с 200*s < (2x+1)*t
    return 200 * s >= (2 * x - 1) * t


t = 1
while not all(ok(t, x) for x in p):
    t += 1
print(t)
