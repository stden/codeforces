#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время O(p(N) * N), где p(30) = 5604 разложения; память O(N): глубина рекурсии не больше N.
int n;
vector<int> parts;

// s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
void gen(int s, int m) {
    if (s == 0) {
        cout << n << " = " << parts[0];
        for (size_t i = 1; i < parts.size(); i++)
            cout << " + " << parts[i];
        cout << '\n';
        return;
    }
    for (int x = min(s, m); x >= 1; x--) {
        parts.push_back(x);
        gen(s - x, x);
        parts.pop_back();
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    gen(n, n);
    return 0;
}
