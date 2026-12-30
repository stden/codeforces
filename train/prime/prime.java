// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
import java.util.Arrays;
import java.util.Scanner;
import java.util.StringJoiner;

public class Main {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        boolean[] s = new boolean[n + 1];
        Arrays.fill(s, 2, n + 1, true);
        for (int i = 2; i * i <= n; i++)
            if (s[i])
                for (int j = i * i; j <= n; j += i)
                    s[j] = false;
        StringJoiner ans = new StringJoiner(" ");
        for (int k = 2; k <= n; k++)
            if (s[k])
                ans.add(Integer.toString(k));
        System.out.println(ans);
    }
}
