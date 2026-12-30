import sys

# Эталон по определению: плитка — A строк в высоту и B столбцов в ширину.
# Перебираем сдвиги сетки oy < A, ox < B и считаем разные плитки, в которые попали пиксели области.
nums = list(map(int, sys.stdin.read().split()))
m, n, a, b = nums[:4]
cells = [(r, c) for r in range(m) for c in range(nums[4 + 2 * r], nums[5 + 2 * r] + 1)]
print(min(len({((r + oy) // a, (c + ox) // b) for r, c in cells})
          for oy in range(a) for ox in range(b)))
