#include <stdio.h>

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).

#define MAXN 100000

long long x[MAXN], y[MAXN];

int main(void) {
    int n, k;
    scanf("%d", &n);
    for (int i = 0; i < n; i++)
        scanf("%lld %lld", &x[i], &y[i]);
    long long x0 = x[0], y0 = y[0];
    for (int i = 0; i < n; i++) {  // координаты вершин относительно p0
        x[i] -= x0;
        y[i] -= y0;
    }
    if (x[1] * y[2] - y[1] * x[2] < 0)  // обход по часовой стрелке: разворачиваем, p0 остаётся первой
        for (int i = 1, j = n - 1; i < j; i++, j--) {
            long long s = x[i]; x[i] = x[j]; x[j] = s;
            s = y[i]; y[i] = y[j]; y[j] = s;
        }
    scanf("%d", &k);
    while (k--) {
        long long a, b;
        scanf("%lld %lld", &a, &b);
        a -= x0;  // q относительно p0
        b -= y0;
        long long c1 = x[1] * b - y[1] * a;  // > 0: q левее луча p0→p1
        long long c2 = x[n - 1] * b - y[n - 1] * a;  // < 0: q правее луча p0→p[n-1]
        if (c1 < 0 || c2 > 0) {
            puts("OUTSIDE");
            continue;
        }
        int lo = 1, hi = n - 1;
        while (hi - lo > 1) {
            int mid = (lo + hi) / 2;
            if (x[mid] * b - y[mid] * a >= 0)
                lo = mid;
            else
                hi = mid;
        }
        long long c = (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo]);
        if (c < 0)
            puts("OUTSIDE");
        else if (c == 0 || c1 == 0 || c2 == 0)
            puts("BORDER");
        else
            puts("INSIDE");
    }
    return 0;
}
