// Решето Эратосфена: s[k] = 1, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N): 10^7 байт.
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<char> s(n + 1, 1);
    s[0] = s[1] = 0;
    for (int i = 2; i * i <= n; i++)
        if (s[i])
            for (int j = i * i; j <= n; j += i)
                s[j] = 0;
    for (int k = 2; k <= n; k++)
        if (s[k])
            cout << (k == 2 ? "" : " ") << k;
    cout << '\n';
    return 0;
}
