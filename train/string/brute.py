import sys

# Эталон по определению: собираем ответ, беря символы строки с конца по одному.
s = sys.stdin.readline().rstrip("\n")
res = ""
for i in range(len(s) - 1, -1, -1):
    res += s[i]
print(res)
