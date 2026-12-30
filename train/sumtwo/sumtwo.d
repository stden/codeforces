// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы int, поэтому long.
import std.stdio, std.conv, std.algorithm, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!long).array;
    int n = nums[0].to!int;
    long x = nums[1];
    auto a = nums[2 .. 2 + n];
    int i = 0, j = n - 1;
    while (i <= j && a[i] + a[j] != x) {
        if (a[i] + a[j] < x)
            i++;
        else
            j--;
    }
    writeln(i <= j ? "YES" : "NO");
}
