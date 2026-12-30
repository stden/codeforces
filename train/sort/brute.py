import sys

# Эталон: сортировка выбором — n раз забираем наименьшее из оставшихся чисел.
# Читает stdin и пишет в stdout, как все эталоны; файлы sort.in/sort.out нужны только решению.
nums = list(map(int, sys.stdin.read().split()))
a = nums[1:]
ans = []
while a:
    m = min(a)
    a.remove(m)
    ans.append(m)
print(*ans)
