// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
#include <iostream>
#include <string>
using namespace std;

const int v[13] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
const string r[13] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t, n;
    cin >> t;
    while (t--) {
        cin >> n;
        string s;
        for (int i = 0; i < 13; i++)
            while (n >= v[i]) {
                s += r[i];
                n -= v[i];
            }
        cout << s << '\n';
    }
    return 0;
}
