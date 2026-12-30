// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
import std.stdio, std.conv, std.algorithm, std.array, std.range;

void main() {
    immutable DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!long).array;
    string[] ans;
    foreach (p; nums.chunks(2)) {
        long n = p[0], b = p[1];
        string s;
        do {
            s = DIG[cast(size_t)(n % b)] ~ s;
            n /= b;
        } while (n > 0);
        ans ~= s;
    }
    writeln(ans.join("\n"));
}
