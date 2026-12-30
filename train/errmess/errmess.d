// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
import std.stdio, std.string;

void main() {
    string s = readln.strip;
    string[] st = ["END"];
    foreach (i; 0 .. s.length + 1) {
        string c = i < s.length ? s[i .. i + 1] : "END";
        if (c == "(")
            st ~= "|";
        else if (c != st[$ - 1]) {
            writefln("at position %d: expected ( or %s, found %s", i + 1, st[$ - 1], c);
            return;
        } else if (c == "|")
            st[$ - 1] = ")";
        else
            st = st[0 .. $ - 1];
    }
    writefln("correct, length = %d", s.length);
}
