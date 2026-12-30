// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
using System;
using System.IO;

class Program {
    static void Main() {
        string[] nums = File.ReadAllText("polygon.in").Split(new char[0], StringSplitOptions.RemoveEmptyEntries);
        int n = int.Parse(nums[0]);
        long[] x = new long[n], y = new long[n];
        for (int i = 0; i < n; i++) {
            x[i] = long.Parse(nums[1 + 2 * i]);
            y[i] = long.Parse(nums[2 + 2 * i]);
        }
        bool left = false, right = false;
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n, k = (i + 2) % n;
            // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
            long cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
            if (cr > 0)
                left = true;
            if (cr < 0)
                right = true;
        }
        File.WriteAllText("polygon.out", left && right ? "NO\n" : "YES\n");
    }
}
