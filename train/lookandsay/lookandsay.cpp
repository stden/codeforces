#include <iostream>
#include <string>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int n;
    cin >> s >> n;
    // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
    // и для каждой группы пишем её длину, затем саму цифру.
    // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
    // Сложность O(суммарной длины всех членов).
    cout << s << '\n';
    for (int k = 1; k < n; k++) {
        string t;
        size_t i = 0;
        while (i < s.size()) {
            size_t j = i;
            while (j < s.size() && s[j] == s[i])
                j++;
            t += to_string(j - i) + s[i]; // группа s[i..j-1]: длина и цифра
            i = j;
        }
        s = t;
        cout << s << '\n';
    }
    return 0;
}
