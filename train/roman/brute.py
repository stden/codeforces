import sys

# Эталон по описанию из условия: сначала пишем число повторением цифр
# (4 = IIII, 9 = VIIII, 40 = XXXX), затем убираем четыре одинаковые цифры
# подряд по принципу вычитания: VIIII -> IX, IIII -> IV, и так же для X и C.
DIGITS = [(1000, "M"), (500, "D"), (100, "C"), (50, "L"), (10, "X"), (5, "V"), (1, "I")]
FIX = [("DCCCC", "CM"), ("CCCC", "CD"), ("LXXXX", "XC"), ("XXXX", "XL"),
       ("VIIII", "IX"), ("IIII", "IV")]

nums = list(map(int, sys.stdin.read().split()))
ans = []
for n in nums[1:]:
    s = ""
    for v, c in DIGITS:
        s += c * (n // v)
        n %= v
    for old, new in FIX:
        s = s.replace(old, new)
    ans.append(s)
print("\n".join(ans))
