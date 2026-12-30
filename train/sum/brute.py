import sys

# Эталон: складываем «в столбик» — цифра за цифрой справа налево, с переносом.
a, b = sys.stdin.read().split()
a, b = a.zfill(len(b)), b.zfill(len(a))
res, carry = [], 0
for da, db in zip(reversed(a), reversed(b)):
    s = int(da) + int(db) + carry
    res.append(str(s % 10))
    carry = s // 10
if carry:
    res.append(str(carry))
print("".join(reversed(res)).lstrip("0") or "0")
