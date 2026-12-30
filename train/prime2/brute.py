import sys

data = sys.stdin.read().split()
p = int(data[0])
# Эталон по определению: p простое, если у него ровно два делителя — 1 и само p (у единицы делитель один).
# Читает stdin и пишет в stdout; файлы prime2.in и prime2.out нужны только решению prime2.py.
print("YES" if sum(p % d == 0 for d in range(1, p + 1)) == 2 else "NO")
