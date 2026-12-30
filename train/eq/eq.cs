using System;
using System.Globalization;

// Идея: числа вроде 0.1 хранятся в двоичной записи неточно, поэтому a + b == c может
// не выполниться для верного равенства (0.1 + 0.2 != 0.3). Сравниваем |a + b - c| с eps.
// Знаков после точки не больше 7: если a + b != c, то |a + b - c| >= 10^-7, а погрешность
// double для чисел до 1000 — около 10^-12. Поэтому eps = 10^-8 надёжно разделяет случаи.
// Время O(1), память O(1).
class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        // InvariantCulture: в дробях точка, а в русской локали Parse ждёт запятую.
        double a = double.Parse(s[0], CultureInfo.InvariantCulture);
        double b = double.Parse(s[1], CultureInfo.InvariantCulture);
        double c = double.Parse(s[2], CultureInfo.InvariantCulture);
        Console.WriteLine(Math.Abs(a + b - c) < 1e-8 ? "YES" : "NO");
    }
}
