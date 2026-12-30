// Сортируем встроенной сортировкой sort из std.algorithm: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sort короче и быстрее.
// Числа до 10^9 помещаются в 32-битный int.
import std.stdio, std.conv, std.algorithm, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!int).array;
    int n = nums[0];
    auto a = nums[1 .. 1 + n];
    sort(a);
    writeln(a.map!(to!string).join(" "));
}
