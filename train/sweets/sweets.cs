// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
// и k раз умножаем его на короткое число с переносом. Время O(k * число цифр).
using System;
using System.Text;

class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(s[0]), m = int.Parse(s[1]);
        int[] d = new int[200]; // цифры ответа, младшая первая
        int len = 1;
        d[0] = 1;
        for (int i = 0; i < Math.Min(n, m); i++) {
            int c = 0; // перенос
            for (int j = 0; j < len; j++) {
                c += d[j] * (n - i);
                d[j] = c % 10;
                c /= 10;
            }
            for (; c > 0; c /= 10)
                d[len++] = c % 10;
        }
        var ans = new StringBuilder();
        for (int j = len - 1; j >= 0; j--)
            ans.Append(d[j]);
        Console.WriteLine(ans);
    }
}
