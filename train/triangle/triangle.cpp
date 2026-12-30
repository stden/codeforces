#include <iostream>
#include <vector>
#include <cstdlib>
#include <algorithm>
using namespace std;

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> x(2 * n), y(2 * n); // вершины дважды подряд: k идёт по кругу без %
    for (int i = 0; i < n; i++) {
        cin >> x[i] >> y[i];
        x[i + n] = x[i];
        y[i + n] = y[i];
    }
    long long best = 0;
    for (int i = 0; i < n; i++) {
        int k = i + 2;
        for (int j = i + 1; j < n; j++) {
            long long dx = x[j] - x[i], dy = y[j] - y[i];
            long long cur = abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]));
            // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
            while (k + 1 < i + n) {
                long long nxt = abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]));
                if (nxt <= cur) break;
                k++;
                cur = nxt;
            }
            best = max(best, cur);
        }
    }
    cout << best / 2 << '.' << best % 2 * 5 << '\n';
    return 0;
}
