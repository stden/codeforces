// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.StringJoiner;
import java.util.StringTokenizer;

public class Main {
    public static void main(String[] args) throws IOException {
        StringTokenizer st = new StringTokenizer(new String(Files.readAllBytes(Paths.get("sort.in"))));
        int n = Integer.parseInt(st.nextToken());
        int[] cnt = new int[1001];
        for (int i = 0; i < n; i++)
            cnt[Integer.parseInt(st.nextToken())]++;
        StringJoiner ans = new StringJoiner(" ");
        for (int v = 1; v <= 1000; v++)
            for (int k = 0; k < cnt[v]; k++)
                ans.add(Integer.toString(v));
        PrintWriter out = new PrintWriter("sort.out");
        out.println(ans);
        out.close();
    }
}
