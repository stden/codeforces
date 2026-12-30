// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
#include <fstream>
#include <vector>
using namespace std;

int main() {
    ifstream in("polygon.in");
    ofstream out("polygon.out");
    int n;
    in >> n;
    vector<long long> x(n), y(n);
    for (int i = 0; i < n; i++)
        in >> x[i] >> y[i];
    bool left = false, right = false;
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n, k = (i + 2) % n;
        // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
        long long cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
        if (cr > 0)
            left = true;
        if (cr < 0)
            right = true;
    }
    out << (left && right ? "NO" : "YES") << '\n';
    return 0;
}
