import std.stdio, std.conv, std.math, std.algorithm, std.array;

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
void main() {
    string all;
    foreach (line; stdin.byLine) all ~= line.idup ~ " ";
    auto v = all.split.map!(s => lround(s.to!double * 1000)).array;
    long a = v[0], b = v[1], c = v[2], d = b * b - 4 * a * c;
    if (a == 0 && b == 0)
        writeln(c == 0 ? -1 : 0);
    else if (a == 0)
        writefln("1 %.10f", -c / cast(double) b);
    else if (d < 0)
        writeln(0);
    else if (d == 0)
        writefln("1 %.10f", -b / (2.0 * a));
    else {
        double x1 = (-b - sqrt(cast(double) d)) / (2.0 * a);
        double x2 = (-b + sqrt(cast(double) d)) / (2.0 * a);
        writefln("2 %.10f %.10f", min(x1, x2), max(x1, x2));
    }
}
