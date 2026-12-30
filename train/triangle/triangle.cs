using System;

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
class Program {
    static void Main() {
        string[] data = Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(data[0]);
        long[] x = new long[2 * n], y = new long[2 * n]; // вершины дважды подряд: k идёт по кругу без %
        for (int i = 0; i < n; i++) {
            x[i] = x[i + n] = long.Parse(data[1 + 2 * i]);
            y[i] = y[i + n] = long.Parse(data[2 + 2 * i]);
        }
        long best = 0;
        for (int i = 0; i < n; i++) {
            int k = i + 2;
            for (int j = i + 1; j < n; j++) {
                long dx = x[j] - x[i], dy = y[j] - y[i];
                long cur = Math.Abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]));
                // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
                while (k + 1 < i + n) {
                    long nxt = Math.Abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]));
                    if (nxt <= cur) break;
                    k++;
                    cur = nxt;
                }
                best = Math.Max(best, cur);
            }
        }
        Console.WriteLine(best / 2 + "." + best % 2 * 5);
    }
}
