import std.stdio, std.conv, std.algorithm, std.array, std.format;

// Идея: format("%b", n) даёт запись n в двоичной системе без ведущих нулей, для 0 — "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в long, поэтому ulong.
// Время O(T * log N).
void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split;
    int t = nums[0].to!int;
    writeln(nums[1 .. t + 1].map!(s => format("%b", s.to!ulong)).join("\n"));
}
