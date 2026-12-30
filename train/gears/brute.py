import sys

nums = list(map(int, sys.stdin.read().split()))
n = nums[0]
a, b = nums[1:1 + n], nums[1 + n:1 + 2 * n]
# Эталон: моделируем по секундам. b[k] — через сколько секунд зелёный зубец
# k-й шестерёнки коснётся оси; за секунду шестерёнка поворачивается на один зубец.
t = 0
while any(b):
    b = [(x - 1) % m for x, m in zip(b, a)]
    t += 1
print(t)
