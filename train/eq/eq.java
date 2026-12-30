import java.util.Scanner;

// Числа вроде 0.1 хранятся в двоичной записи неточно, поэтому a + b == c может
// не выполниться для верного равенства (0.1 + 0.2 != 0.3). Сравниваем |a + b - c| с eps.
// Знаков после точки не больше 7: если a + b != c, то |a + b - c| >= 10^-7, а погрешность
// double для чисел до 1000 — около 10^-12. Поэтому eps = 10^-8 надёжно разделяет случаи.
// Время O(1), память O(1).
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        // Double.parseDouble всегда ждёт точку, а sc.nextDouble() в русской локали — запятую.
        double a = Double.parseDouble(sc.next());
        double b = Double.parseDouble(sc.next());
        double c = Double.parseDouble(sc.next());
        System.out.println(Math.abs(a + b - c) < 1e-8 ? "YES" : "NO");
    }
}
