import std.stdio;

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в int, поэтому long.
void main() {
    long a, b;
    readf(" %d %d", a, b);
    while (b > 0) {
        long r = a % b;
        a = b;
        b = r;
    }
    writeln(a);
}
