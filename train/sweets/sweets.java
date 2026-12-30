// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (BigInteger). Время O(k) умножений.
import java.math.BigInteger;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), m = sc.nextInt();
        BigInteger ans = BigInteger.ONE;
        for (int i = 0; i < Math.min(n, m); i++)
            ans = ans.multiply(BigInteger.valueOf(n - i));
        System.out.println(ans);
    }
}
