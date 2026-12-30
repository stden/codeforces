// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), m = 1 << n;
        int[] c = new int[m], f = new int[m];
        for (int v = 0; v < m; v++)
            c[v] = sc.nextInt();
        f[0] = c[0];
        for (int v = 1; v < m; v++) {
            int best = 0;
            for (int j = 0; j < n; j++)
                if ((v & (1 << j)) != 0)
                    best = Math.max(best, f[v ^ (1 << j)]);
            f[v] = c[v] + best;
        }
        System.out.println(f[m - 1]);
    }
}
