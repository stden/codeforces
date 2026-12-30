using System;

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в int, поэтому long.
class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        long a = long.Parse(s[0]), b = long.Parse(s[1]);
        while (b > 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        Console.WriteLine(a);
    }
}
