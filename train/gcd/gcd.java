import java.util.Scanner;

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в int, поэтому long.
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long a = sc.nextLong(), b = sc.nextLong();
        while (b > 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        System.out.println(a);
    }
}
