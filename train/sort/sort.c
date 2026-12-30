// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
#include <stdio.h>

int cnt[1001];

int main(void) {
    int n, i, v, k;
    freopen("sort.in", "r", stdin);
    freopen("sort.out", "w", stdout);
    scanf("%d", &n);
    for (i = 0; i < n; i++) {
        scanf("%d", &v);
        cnt[v]++;
    }
    for (v = 1; v <= 1000; v++)
        for (k = 0; k < cnt[v]; k++) {
            n--; // осталось вывести n чисел; после последнего — перевод строки
            printf("%d%c", v, n > 0 ? ' ' : '\n');
        }
    return 0;
}
