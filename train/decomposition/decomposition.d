import std.stdio, std.conv, std.string, std.algorithm, std.array;

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
void main() {
    int n = readln.strip.to!int;
    string[] ans;
    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    void gen(int s, int m, int[] parts) {
        if (s == 0) {
            ans ~= text(n, " = ", parts.map!(to!string).join(" + "));
            return;
        }
        foreach_reverse (x; 1 .. min(s, m) + 1)
            gen(s - x, x, parts ~ x);
    }
    gen(n, n, []);
    writeln(ans.join("\n"));
}
