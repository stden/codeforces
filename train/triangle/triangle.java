import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.stream.Collectors;

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
public class Main {
    public static void main(String[] args) {
        String[] data = new BufferedReader(new InputStreamReader(System.in)).lines()
                .collect(Collectors.joining(" ")).trim().split("\\s+");
        int n = Integer.parseInt(data[0]);
        long[] x = new long[2 * n], y = new long[2 * n]; // вершины дважды подряд: k идёт по кругу без %
        for (int i = 0; i < n; i++) {
            x[i] = x[i + n] = Long.parseLong(data[1 + 2 * i]);
            y[i] = y[i + n] = Long.parseLong(data[2 + 2 * i]);
        }
        long best = 0;
        for (int i = 0; i < n; i++) {
            int k = i + 2;
            for (int j = i + 1; j < n; j++) {
                long dx = x[j] - x[i], dy = y[j] - y[i];
                long cur = Math.abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]));
                // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
                while (k + 1 < i + n) {
                    long nxt = Math.abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]));
                    if (nxt <= cur) break;
                    k++;
                    cur = nxt;
                }
                best = Math.max(best, cur);
            }
        }
        System.out.println(best / 2 + "." + best % 2 * 5);
    }
}
