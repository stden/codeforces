import std.stdio, std.conv, std.algorithm, std.array;

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).
void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto v = all.split.map!(to!long).array;
    int n = cast(int) v[0];
    long x0 = v[1], y0 = v[2];
    auto x = new long[n], y = new long[n];
    foreach (i; 0 .. n) { // координаты вершин относительно p0
        x[i] = v[1 + 2 * i] - x0;
        y[i] = v[2 + 2 * i] - y0;
    }
    if (x[1] * y[2] - y[1] * x[2] < 0) { // обход по часовой стрелке: разворачиваем, p0 остаётся первой
        x[1 .. $].reverse();
        y[1 .. $].reverse();
    }
    int k = cast(int) v[2 * n + 1];
    string[] ans;
    foreach (t; 0 .. k) {
        long a = v[2 * n + 2 + 2 * t] - x0; // q относительно p0
        long b = v[2 * n + 3 + 2 * t] - y0;
        long c1 = x[1] * b - y[1] * a; // > 0: q левее луча p0→p1
        long c2 = x[n - 1] * b - y[n - 1] * a; // < 0: q правее луча p0→p[n-1]
        if (c1 < 0 || c2 > 0) {
            ans ~= "OUTSIDE";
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
            ans ~= "OUTSIDE";
        else if (c == 0 || c1 == 0 || c2 == 0)
            ans ~= "BORDER";
        else
            ans ~= "INSIDE";
    }
    writeln(ans.join("\n"));
}
