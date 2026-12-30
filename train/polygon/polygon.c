// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
#include <stdio.h>

#define MAXN 100000

long long x[MAXN], y[MAXN];

int main(void) {
    int n, i, j, k, left = 0, right = 0;
    long long cr;
    freopen("polygon.in", "r", stdin);
    freopen("polygon.out", "w", stdout);
    scanf("%d", &n);
    for (i = 0; i < n; i++)
        scanf("%lld %lld", &x[i], &y[i]);
    for (i = 0; i < n; i++) {
        j = (i + 1) % n;
        k = (i + 2) % n;
        // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
        cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
        if (cr > 0)
            left = 1;
        if (cr < 0)
            right = 1;
    }
    puts(left && right ? "NO" : "YES");
    return 0;
}
