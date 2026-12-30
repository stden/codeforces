// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
import std.stdio, std.file, std.conv, std.algorithm, std.array;

void main() {
    auto nums = readText("polygon.in").split.map!(to!long).array;
    int n = nums[0].to!int;
    auto x = new long[n], y = new long[n];
    foreach (i; 0 .. n) {
        x[i] = nums[1 + 2 * i];
        y[i] = nums[2 + 2 * i];
    }
    bool left = false, right = false;
    foreach (i; 0 .. n) {
        int j = (i + 1) % n, k = (i + 2) % n;
        // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
        long cr = (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
        if (cr > 0)
            left = true;
        if (cr < 0)
            right = true;
    }
    File("polygon.out", "w").writeln(left && right ? "NO" : "YES");
}
