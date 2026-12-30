#include <iostream>
#include <string>
using namespace std;

// Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; для n = 0 ответ "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в long long,
// поэтому unsigned long long. Время O(T * log N).
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        unsigned long long n;
        cin >> n;
        string s;
        do {
            s = char('0' + n % 2) + s;
            n /= 2;
        } while (n > 0);
        cout << s << '\n';
    }
    return 0;
}
