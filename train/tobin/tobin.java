import java.math.BigInteger;
import java.util.Scanner;

// Решение: new BigInteger(s).toString(2) даёт запись числа в двоичной системе без ведущих нулей,
// для 0 — "0". В тестах есть число 2^63 (больше 10^18 из условия), оно не помещается в long,
// поэтому BigInteger. Время O(T * log N).
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int t = sc.nextInt();
        StringBuilder ans = new StringBuilder();
        for (int i = 0; i < t; i++) {
            ans.append(new BigInteger(sc.next()).toString(2)).append('\n');
        }
        System.out.print(ans);
    }
}
