// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — long long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
#include <iostream>
#include <string>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const string DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    long long n, b;
    while (cin >> n >> b) {
        string s;
        do {
            s = DIG[n % b] + s;
            n /= b;
        } while (n > 0);
        cout << s << '\n';
    }
    return 0;
}
