// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.StringTokenizer;

public class Main {
    public static void main(String[] args) throws Exception {
        final String DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        StringBuilder all = new StringBuilder();
        for (String line = in.readLine(); line != null; line = in.readLine())
            all.append(line).append(' ');
        StringTokenizer st = new StringTokenizer(all.toString());
        StringBuilder ans = new StringBuilder();
        while (st.hasMoreTokens()) {
            long n = Long.parseLong(st.nextToken()), b = Long.parseLong(st.nextToken());
            String s = "";
            do {
                s = DIG.charAt((int) (n % b)) + s;
                n /= b;
            } while (n > 0);
            ans.append(s).append('\n');
        }
        System.out.print(ans);
    }
}
