import java.io.*;

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).
public class Main {
    static StreamTokenizer in = new StreamTokenizer(new BufferedReader(new InputStreamReader(System.in)));

    static long next() throws IOException {
        in.nextToken();
        return (long) in.nval;
    }

    public static void main(String[] args) throws IOException {
        int n = (int) next();
        long[] x = new long[n], y = new long[n];
        for (int i = 0; i < n; i++) {
            x[i] = next();
            y[i] = next();
        }
        long x0 = x[0], y0 = y[0];
        for (int i = 0; i < n; i++) {  // координаты вершин относительно p0
            x[i] -= x0;
            y[i] -= y0;
        }
        if (x[1] * y[2] - y[1] * x[2] < 0)  // обход по часовой стрелке: разворачиваем, p0 остаётся первой
            for (int i = 1, j = n - 1; i < j; i++, j--) {
                long s = x[i]; x[i] = x[j]; x[j] = s;
                s = y[i]; y[i] = y[j]; y[j] = s;
            }
        int k = (int) next();
        StringBuilder ans = new StringBuilder();
        for (int t = 0; t < k; t++) {
            long a = next() - x0;  // q относительно p0
            long b = next() - y0;
            long c1 = x[1] * b - y[1] * a;  // > 0: q левее луча p0→p1
            long c2 = x[n - 1] * b - y[n - 1] * a;  // < 0: q правее луча p0→p[n-1]
            if (c1 < 0 || c2 > 0) {
                ans.append("OUTSIDE\n");
                continue;
            }
            int lo = 1, hi = n - 1;
            while (hi - lo > 1) {
                int mid = (lo + hi) / 2;
                if (x[mid] * b - y[mid] * a >= 0)
                    lo = mid;
                else
                    hi = mid;
            }
            long c = (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo]);
            if (c < 0)
                ans.append("OUTSIDE\n");
            else if (c == 0 || c1 == 0 || c2 == 0)
                ans.append("BORDER\n");
            else
                ans.append("INSIDE\n");
        }
        System.out.print(ans);
    }
}
