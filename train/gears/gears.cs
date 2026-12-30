using System;

// Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a[k] == b[k].
// Перебираем только моменты касания первой шестерёнки: b[0], b[0] + a[0], b[0] + 2 a[0], ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного int.
// Шагов не больше НОК(a) / a[0] <= 115 150. Время O(N * НОК(a) / a[0]), память O(N).
class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(s[0]);
        int[] a = new int[n], b = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = int.Parse(s[1 + i]);
            b[i] = int.Parse(s[1 + n + i]);
        }
        // Проверяем шестерёнки по очереди. Если k-я не подходит, берём следующий
        // момент касания первой шестерёнки и проверяем всех заново.
        int t = b[0], k = 0;
        while (k < n)
            if (t % a[k] == b[k])
                k++;
            else {
                t += a[0];
                k = 0;
            }
        Console.WriteLine(t);
    }
}
