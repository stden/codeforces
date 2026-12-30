// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
using System;
using System.Text;

class Program {
    static void Main() {
        const string DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        string[] t = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        var ans = new StringBuilder();
        for (int i = 0; i + 1 < t.Length; i += 2) {
            long n = long.Parse(t[i]), b = long.Parse(t[i + 1]);
            string s = "";
            do {
                s = DIG[(int)(n % b)] + s;
                n /= b;
            } while (n > 0);
            ans.AppendLine(s);
        }
        Console.Write(ans);
    }
}
