import std.stdio, std.conv, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto tok = all.split;
    string s = tok[0];
    int n = tok[1].to!int;
    // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
    // и для каждой группы пишем её длину, затем саму цифру.
    // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
    // Сложность O(суммарной длины всех членов).
    writeln(s);
    foreach (k; 1 .. n) {
        string t;
        size_t i = 0;
        while (i < s.length) {
            size_t j = i;
            while (j < s.length && s[j] == s[i])
                j++;
            t ~= to!string(j - i) ~ s[i]; // группа s[i..j-1]: длина и цифра
            i = j;
        }
        s = t;
        writeln(s);
    }
}
