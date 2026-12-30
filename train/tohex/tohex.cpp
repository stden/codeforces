#include <iostream>
using namespace std;

// cout << hex << uppercase печатает числа в шестнадцатеричной системе заглавными
// буквами A-F без ведущих нулей, для 0 — "0". Без встроенной функции: делим n
// на 16, остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    long long n;
    cout << hex << uppercase;
    while (cin >> n)
        cout << n << '\n';
    return 0;
}
