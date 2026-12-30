// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    int m = 1 << n;
    vector<int> c(m), f(m);
    for (int v = 0; v < m; v++)
        cin >> c[v];
    f[0] = c[0];
    for (int v = 1; v < m; v++) {
        int best = 0;
        for (int j = 0; j < n; j++)
            if (v & (1 << j))
                best = max(best, f[v ^ (1 << j)]);
        f[v] = c[v] + best;
    }
    cout << f[m - 1] << '\n';
    return 0;
}
