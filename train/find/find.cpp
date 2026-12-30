// Идея: кладём числа последовательности в хеш-множество unordered_set. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n).
#include <iostream>
#include <unordered_set>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    unordered_set<int> s;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        s.insert(x);
    }
    for (int j = 0; j < k; j++) {
        int x;
        cin >> x;
        cout << (s.count(x) ? "YES" : "NO") << '\n';
    }
    return 0;
}
