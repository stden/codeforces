import java.util.Scanner;

// Зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a[k] == b[k].
// Перебираем только моменты касания первой шестерёнки: b[0], b[0] + a[0], b[0] + 2 a[0], ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного int.
// Шагов не больше НОК(a) / a[0] <= 115 150. Время O(N * НОК(a) / a[0]), память O(N).
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n], b = new int[n];
        for (int k = 0; k < n; k++)
            a[k] = sc.nextInt();
        for (int k = 0; k < n; k++)
            b[k] = sc.nextInt();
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
        System.out.println(t);
    }
}
