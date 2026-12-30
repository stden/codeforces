import java.util.Scanner;

// Рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
public class Main {
    static int n, k;
    static int[] a = new int[30];
    static StringBuilder ans = new StringBuilder();

    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое; a[0..k-1] — слагаемые.
    static void gen(int s, int m) {
        if (s == 0) {
            ans.append(n).append(" = ").append(a[0]);
            for (int i = 1; i < k; i++)
                ans.append(" + ").append(a[i]);
            ans.append('\n');
            return;
        }
        for (int x = Math.min(s, m); x >= 1; x--) {
            a[k++] = x;
            gen(s - x, x);
            k--;
        }
    }

    public static void main(String[] args) {
        n = new Scanner(System.in).nextInt();
        gen(n, n);
        System.out.print(ans);
    }
}
