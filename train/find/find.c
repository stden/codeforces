// Идея: сортируем числа последовательности (qsort), затем каждый запрос ищем бинарным
// поиском (bsearch) за O(log n). Просмотр всей последовательности на каждый запрос —
// n * k = 1.5 * 10^9 сравнений, долго. Время O((n + k) log n), память O(n).
#include <stdio.h>
#include <stdlib.h>

int a[5000];

int cmp(const void *p, const void *q) {
    int x = *(const int *)p, y = *(const int *)q;
    return (x > y) - (x < y);
}

int main(void) {
    int n, k, i, x;
    scanf("%d %d", &n, &k);
    for (i = 0; i < n; i++)
        scanf("%d", &a[i]);
    qsort(a, n, sizeof(int), cmp);
    for (i = 0; i < k; i++) {
        scanf("%d", &x);
        puts(bsearch(&x, a, n, sizeof(int), cmp) ? "YES" : "NO");
    }
    return 0;
}
