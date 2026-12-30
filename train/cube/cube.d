// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
import std.stdio, std.conv, std.algorithm, std.array;

void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto nums = all.split.map!(to!int).array;
    int n = nums[0], m = 1 << n;
    auto c = nums[1 .. 1 + m];
    auto f = new int[m];
    f[0] = c[0];
    foreach (v; 1 .. m) {
        int best = 0;
        foreach (j; 0 .. n)
            if (v & (1 << j))
                best = max(best, f[v ^ (1 << j)]);
        f[v] = c[v] + best;
    }
    writeln(f[m - 1]);
}
