import sys

DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# Идея: делим n на b; остаток — младшая цифра, частное переводим дальше.
# Цифры 10..35 записываются буквами A..Z. Для n = 0 цикл не выполнится, выводим "0".
# Время O(K * log N), K — количество строк; читаем пары до конца ввода.
nums = list(map(int, sys.stdin.read().split()))
ans = []
for n, b in zip(nums[::2], nums[1::2]):
    s = ""
    while n > 0:
        s = DIG[n % b] + s
        n //= b
    ans.append(s or "0")
print("\n".join(ans))
