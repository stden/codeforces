// Идея: кладём числа последовательности в хеш-таблицу (ассоциативный массив bool[int]).
// Проверка «есть ли x» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
import std.stdio, std.conv, std.algorithm, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!int).array;
    int n = nums[0];
    bool[int] s;
    foreach (x; nums[2 .. 2 + n]) s[x] = true;
    string[] ans;
    foreach (x; nums[2 + n .. $]) ans ~= (x in s) ? "YES" : "NO";
    writeln(ans.join("\n"));
}
