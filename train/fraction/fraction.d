import std.stdio, std.string, std.conv, std.algorithm, std.array;

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
void main() {
    int n = readln.strip.to!int;
    int r = 0;
    while ((r + 1) * (r + 1) <= n)
        r++;
    if (r * r == n) {
        writefln("[%d]", r);
        return;
    }
    int[] per;
    int m = 0, d = 1, a = r;
    while (a != 2 * r) {
        m = d * a - m;
        d = (n - m * m) / d;
        a = (r + m) / d;
        per ~= a;
    }
    writefln("[%d;(%s)]", r, per.map!(to!string).join(","));
}
