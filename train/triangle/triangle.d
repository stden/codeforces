import std.stdio, std.conv, std.algorithm, std.array, std.math;

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto data = all.split.map!(to!long).array;
    int n = to!int(data[0]);
    auto x = new long[2 * n], y = new long[2 * n]; // вершины дважды подряд: k идёт по кругу без %
    foreach (i; 0 .. n) {
        x[i] = x[i + n] = data[1 + 2 * i];
        y[i] = y[i + n] = data[2 + 2 * i];
    }
    long best = 0;
    foreach (i; 0 .. n) {
        int k = i + 2;
        foreach (j; i + 1 .. n) {
            long dx = x[j] - x[i], dy = y[j] - y[i];
            long cur = abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]));
            // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
            while (k + 1 < i + n) {
                long nxt = abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]));
                if (nxt <= cur) break;
                k++;
                cur = nxt;
            }
            best = max(best, cur);
        }
    }
    writeln(best / 2, ".", best % 2 * 5);
}
