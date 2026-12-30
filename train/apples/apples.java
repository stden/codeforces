import java.util.Scanner;

// Разложим яблоки в ряд и пронумеруем от 1 до n. Тройке (x, y, z) соответствуют
// номера p1 = x, p2 = x + y, p3 = x + y + z, где 1 <= p1 < p2 < p3 <= n, и наоборот:
// по трём номерам x, y и z восстанавливаются однозначно. Значит, ответ — число способов
// выбрать 3 номера из n: C(n, 3) = n (n - 1) (n - 2) / 6. Время O(1).
// При n = 2000 произведение около 8 * 10^9 > 2^31, поэтому n типа long (64 бита).
public class Main {
    public static void main(String[] args) {
        long n = new Scanner(System.in).nextLong();
        System.out.println(n * (n - 1) * (n - 2) / 6);
    }
}
