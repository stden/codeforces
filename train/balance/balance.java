// Запишем w в уравновешенной троичной системе (цифры -1, 0, 1). От лёгкой гирьки
// к тяжёлым смотрим на остаток w от деления на 3: 1 — гирька на правую чашу, предмету
// остаётся w - 1; 2 — гирька на левую чашу к предмету, там уже w + 1; 0 — гирька не нужна.
// Теперь w делится на 3: делим и берём следующую гирьку, она в 3 раза тяжелее.
// Время O(log w), не больше 20 шагов; хватит 32-битного целого: w + 1 < 2^31.
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int w = new Scanner(System.in).nextInt();
        String left = "", right = "";
        for (int k = 1; w > 0; k++) {
            if (w % 3 == 1) {
                right += k + " ";
                w--;
            } else if (w % 3 == 2) {
                left += k + " ";
                w++;
            }
            w /= 3;
        }
        System.out.println(left);
        System.out.println(right);
    }
}
