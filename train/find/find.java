// Кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
// Ввод большой (до 3 МБ), поэтому StreamTokenizer вместо Scanner.
import java.io.*;
import java.util.HashSet;

public class Main {
    public static void main(String[] args) throws IOException {
        StreamTokenizer in = new StreamTokenizer(new BufferedReader(new InputStreamReader(System.in)));
        in.nextToken();
        int n = (int) in.nval;
        in.nextToken();
        int k = (int) in.nval;
        HashSet<Integer> s = new HashSet<Integer>();
        for (int i = 0; i < n; i++) {
            in.nextToken();
            s.add((int) in.nval);
        }
        StringBuilder ans = new StringBuilder();
        for (int j = 0; j < k; j++) {
            in.nextToken();
            ans.append(s.contains((int) in.nval) ? "YES" : "NO").append('\n');
        }
        System.out.print(ans);
    }
}
