// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (BigInt). Время O(k) умножений.
import std.stdio, std.bigint, std.algorithm;

void main() {
    int n, m;
    readf(" %d %d", &n, &m);
    BigInt ans = 1;
    foreach (i; 0 .. min(n, m))
        ans *= n - i;
    writeln(ans);
}
