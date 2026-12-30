import sys

# Эталон по определению: считаем N! по модулю N^2.
n = int(sys.stdin.read())
f = 1
for i in range(1, n + 1):
    f = f * i % (n * n)
print("YES" if f == 0 else "NO")
