// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.StringTokenizer;

public class Main {
    public static void main(String[] args) throws IOException {
        StringTokenizer st = new StringTokenizer(new String(Files.readAllBytes(Paths.get("polygon.in"))));
        int n = Integer.parseInt(st.nextToken());
        long[] x = new long[n], y = new long[n];
        for (int i = 0; i < n; i++) {
            x[i] = Long.parseLong(st.nextToken());
            y[i] = Long.parseLong(st.nextToken());
        }
        boolean left = false, right = false;
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n, k = (i + 2) % n;
            // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
            long cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
            if (cr > 0)
                left = true;
            if (cr < 0)
                right = true;
        }
        PrintWriter out = new PrintWriter("polygon.out");
        out.println(left && right ? "NO" : "YES");
        out.close();
    }
}
