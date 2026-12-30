#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (long long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
int main() {
    double x, y, z;
    cin >> x >> y >> z;
    long long a = llround(x * 1000), b = llround(y * 1000), c = llround(z * 1000);
    long long d = b * b - 4 * a * c;
    cout << fixed << setprecision(10);
    if (a == 0 && b == 0)
        cout << (c == 0 ? -1 : 0) << '\n';
    else if (a == 0)
        cout << "1 " << (double)-c / b << '\n';
    else if (d < 0)
        cout << "0\n";
    else if (d == 0)
        cout << "1 " << (double)-b / (2 * a) << '\n';
    else {
        double x1 = (-b - sqrt((double)d)) / (2 * a);
        double x2 = (-b + sqrt((double)d)) / (2 * a);
        cout << "2 " << min(x1, x2) << ' ' << max(x1, x2) << '\n';
    }
    return 0;
}
