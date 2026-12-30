import sys

# Идея: format(x, "b") даёт запись x в двоичной системе без ведущих нулей, для 0 — "0".
# Без встроенной функции: делим x на 2, остатки от деления — цифры справа налево.
# Время O(T * log N), память O(T * log N) на ответ.
nums = sys.stdin.read().split()
t = int(nums[0])
print("\n".join(format(int(s), "b") for s in nums[1:t + 1]))
