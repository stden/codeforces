// Числа Фибоначчи по определению: F_0 = F_1 = 1, каждое следующее — сумма двух предыдущих.
// Храним только два последних числа. Самое большое F_91 = 7540113804746346429 < 2^63,
// поэтому хватает типа long. Цикл заканчивается на b = F_n, а F_(n+1) не считает:
// F_92 в long уже не поместилось бы. При n = 0 и n = 1 цикл не выполняется, ответ 1.
// Время O(n), память O(1).
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        long a = 1, b = 1; // a = F_(i-1), b = F_i, начинаем с i = 1
        for (int i = 2; i <= n; i++) {
            long c = a + b;
            a = b;
            b = c;
        }
        System.out.println(b);
    }
}
