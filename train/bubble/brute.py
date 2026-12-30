import sys

# Эталон — сортировка пузырьком, как в условии: проходим по массиву и меняем соседей,
# стоящих не по порядку; проходов не больше n - 1, останавливаемся, если обменов не было. O(n²).
data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
for i in range(n - 1):
    swapped = False
    for j in range(n - 1 - i):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
            swapped = True
    if not swapped:
        break
print(*a)
