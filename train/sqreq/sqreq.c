#include <stdio.h>
#include <math.h>

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (long long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
int main(void) {
    double x, y, z;
    long long a, b, c, d;
    scanf("%lf %lf %lf", &x, &y, &z);
    a = llround(x * 1000);
    b = llround(y * 1000);
    c = llround(z * 1000);
    d = b * b - 4 * a * c;
    if (a == 0 && b == 0)
        printf("%d\n", c == 0 ? -1 : 0);
    else if (a == 0)
        printf("1 %.10f\n", (double)-c / b);
    else if (d < 0)
        printf("0\n");
    else if (d == 0)
        printf("1 %.10f\n", (double)-b / (2 * a));
    else {
        double x1 = (-b - sqrt((double)d)) / (2 * a);
        double x2 = (-b + sqrt((double)d)) / (2 * a);
        printf("2 %.10f %.10f\n", fmin(x1, x2), fmax(x1, x2));
    }
    return 0;
}
