# -*- coding: utf-8 -*-
# Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
# Для n = 0 цикл не выполнится, выводим "0".
# Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
import sys

DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
nums = list(map(int, sys.stdin.read().split()))
ans = []
for n, b in zip(nums[::2], nums[1::2]):
    s = ""
    while n > 0:
        s = DIG[n % b] + s
        n //= b
    ans.append(s or "0")
print("\n".join(ans))
