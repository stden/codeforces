import std.algorithm, std.range, std.stdio;

// Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a[k] == b[k].
// Перебираем только моменты касания первой шестерёнки: b[0], b[0] + a[0], b[0] + 2 a[0], ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного int.
// Шагов не больше НОК(a) / a[0] <= 115 150. Время O(N * НОК(a) / a[0]), память O(N).
void main() {
    int n;
    readf(" %d", &n);
    auto a = new int[n], b = new int[n];
    foreach (ref x; a)
        readf(" %d", &x);
    foreach (ref x; b)
        readf(" %d", &x);
    int t = b[0];
    while (iota(n).any!(k => t % a[k] != b[k]))
        t += a[0];
    writeln(t);
}
