// Решение: числа и их сумма доходят до 2^63 - 1. В int (до 2^31 - 1) они не помещаются,
// а 64-битный знаковый long вмещает ровно до 2^63 - 1, поэтому складываем в нём
// без переполнения. Время O(1), память O(1).
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long a = sc.nextLong(), b = sc.nextLong();
        System.out.println(a + b);
    }
}
