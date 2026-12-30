using System;
using System.Collections.Generic;
using System.Text;

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
class Program {
    static int n;
    static List<int> parts = new List<int>();
    static StringBuilder ans = new StringBuilder();

    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    static void Gen(int s, int m) {
        if (s == 0) {
            ans.Append(n).Append(" = ").Append(string.Join(" + ", parts)).Append('\n');
            return;
        }
        for (int x = Math.Min(s, m); x >= 1; x--) {
            parts.Add(x);
            Gen(s - x, x);
            parts.RemoveAt(parts.Count - 1);
        }
    }

    static void Main() {
        n = int.Parse(Console.In.ReadToEnd().Trim());
        Gen(n, n);
        Console.Write(ans);
    }
}
