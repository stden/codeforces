// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
// и k раз умножаем его на короткое число с переносом. Время O(k * число цифр).
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> d(1, 1); // цифры ответа, младшая первая
    for (int i = 0; i < min(n, m); i++) {
        int c = 0; // перенос
        for (size_t j = 0; j < d.size(); j++) {
            c += d[j] * (n - i);
            d[j] = c % 10;
            c /= 10;
        }
        for (; c > 0; c /= 10)
            d.push_back(c % 10);
    }
    for (int j = (int)d.size() - 1; j >= 0; j--)
        cout << d[j];
    cout << '\n';
    return 0;
}
