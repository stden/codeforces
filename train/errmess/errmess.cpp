// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    string s;
    cin >> s;
    vector<string> st(1, "END");
    for (size_t i = 0; i <= s.size(); i++) {
        string c = i < s.size() ? s.substr(i, 1) : "END";
        if (c == "(")
            st.push_back("|");
        else if (c != st.back()) {
            cout << "at position " << i + 1 << ": expected ( or " << st.back() << ", found " << c << '\n';
            return 0;
        } else if (c == "|")
            st.back() = ")";
        else
            st.pop_back();
    }
    cout << "correct, length = " << s.size() << '\n';
    return 0;
}
