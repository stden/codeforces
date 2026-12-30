using System;
using System.Globalization;

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
class Program {
    static void Main() {
        string[] s = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        CultureInfo inv = CultureInfo.InvariantCulture;
        long a = (long)Math.Round(double.Parse(s[0], inv) * 1000);
        long b = (long)Math.Round(double.Parse(s[1], inv) * 1000);
        long c = (long)Math.Round(double.Parse(s[2], inv) * 1000);
        long d = b * b - 4 * a * c;
        if (a == 0 && b == 0)
            Console.WriteLine(c == 0 ? "-1" : "0");
        else if (a == 0)
            Console.WriteLine("1 " + ((double)-c / b).ToString("F10", inv));
        else if (d < 0)
            Console.WriteLine("0");
        else if (d == 0)
            Console.WriteLine("1 " + ((double)-b / (2 * a)).ToString("F10", inv));
        else {
            double x1 = (-b - Math.Sqrt(d)) / (2 * a);
            double x2 = (-b + Math.Sqrt(d)) / (2 * a);
            Console.WriteLine("2 " + Math.Min(x1, x2).ToString("F10", inv) + " " + Math.Max(x1, x2).ToString("F10", inv));
        }
    }
}
