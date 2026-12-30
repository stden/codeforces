// Два указателя: i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Цикл идёт, пока i <= j: индексы могут совпадать (x = a[i] + a[i]).
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы int, поэтому long.
// Ввод до 1 МБ, поэтому StreamTokenizer, а не Scanner.
import java.io.*;

public class Main {
    public static void main(String[] args) throws IOException {
        StreamTokenizer in = new StreamTokenizer(new BufferedReader(new InputStreamReader(System.in)));
        in.nextToken();
        int n = (int) in.nval;
        in.nextToken();
        long x = (long) in.nval;
        long[] a = new long[n];
        for (int k = 0; k < n; k++) {
            in.nextToken();
            a[k] = (long) in.nval;
        }
        int i = 0, j = n - 1;
        while (i <= j && a[i] + a[j] != x) {
            if (a[i] + a[j] < x)
                i++;
            else
                j--;
        }
        System.out.println(i <= j ? "YES" : "NO");
    }
}
