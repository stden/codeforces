import java.util.Scanner;

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
public class Main {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        int r = 0;
        while ((r + 1) * (r + 1) <= n)
            r++;
        if (r * r == n) {
            System.out.println("[" + r + "]");
            return;
        }
        StringBuilder per = new StringBuilder();
        int m = 0, d = 1, a = r;
        while (a != 2 * r) {
            m = d * a - m;
            d = (n - m * m) / d;
            a = (r + m) / d;
            per.append(a);
            if (a != 2 * r)
                per.append(',');
        }
        System.out.println("[" + r + ";(" + per + ")]");
    }
}
