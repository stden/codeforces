import java.util.Locale;
import java.util.Scanner;

// У a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long a = Math.round(Double.parseDouble(sc.next()) * 1000);
        long b = Math.round(Double.parseDouble(sc.next()) * 1000);
        long c = Math.round(Double.parseDouble(sc.next()) * 1000);
        long d = b * b - 4 * a * c;
        if (a == 0 && b == 0)
            System.out.println(c == 0 ? -1 : 0);
        else if (a == 0)
            System.out.printf(Locale.US, "1 %.10f\n", (double) -c / b);
        else if (d < 0)
            System.out.println(0);
        else if (d == 0)
            System.out.printf(Locale.US, "1 %.10f\n", (double) -b / (2 * a));
        else {
            double x1 = (-b - Math.sqrt(d)) / (2 * a);
            double x2 = (-b + Math.sqrt(d)) / (2 * a);
            System.out.printf(Locale.US, "2 %.10f %.10f\n", Math.min(x1, x2), Math.max(x1, x2));
        }
    }
}
