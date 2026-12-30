// Идея: getline читает строку целиком вместе с пробелами (без перевода строки),
// reverse переставляет её символы от последнего к первому.
// Время O(n), память O(n), n — длина строки.
#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    getline(cin, s);
    reverse(s.begin(), s.end());
    cout << s << '\n';
    return 0;
}
