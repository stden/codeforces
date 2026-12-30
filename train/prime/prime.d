// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
import std.stdio, std.conv, std.string, std.algorithm, std.range, std.array;

void main() {
    int n = readln.strip.to!int;
    auto s = new bool[n + 1];
    s[] = true;
    s[0] = s[1] = false;
    for (int i = 2; i * i <= n; i++)
        if (s[i])
            for (int j = i * i; j <= n; j += i)
                s[j] = false;
    writeln(iota(2, n + 1).filter!(k => s[k]).map!(to!string).join(" "));
}
