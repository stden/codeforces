import sys
from itertools import groupby

x, n = sys.stdin.read().split()
# Эталон: groupby сам разбивает строку на группы одинаковых цифр подряд.
s = x
ans = []
for _ in range(int(n)):
    ans.append(s)
    s = "".join(str(len(list(g))) + d for d, g in groupby(s))
print("\n".join(ans))
