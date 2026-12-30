// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы int (2^31 - 1),
// поэтому числа храним в long long.
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long x;
    cin >> n >> x;
    vector<long long> a(n);
    for (int k = 0; k < n; k++)
        cin >> a[k];
    int i = 0, j = n - 1;
    while (i <= j && a[i] + a[j] != x) {
        if (a[i] + a[j] < x)
            i++;
        else
            j--;
    }
    cout << (i <= j ? "YES" : "NO") << '\n';
    return 0;
}
