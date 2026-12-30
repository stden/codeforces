// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
using System;

class Program {
    // Вектор из точки p в точку q; точка и вектор — массивы {x, y}.
    static int[] Vec(int[] p, int[] q) {
        return new int[] { q[0] - p[0], q[1] - p[1] };
    }

    // Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
    static int Cross(int[] u, int[] v) {
        return u[0] * v[1] - u[1] * v[0];
    }

    // Скалярное произведение: 0 — векторы перпендикулярны; Dot(u, u) — квадрат длины.
    static int Dot(int[] u, int[] v) {
        return u[0] * v[0] + u[1] * v[1];
    }

    // Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
    static bool Left(int[] p, int[] q, int[] r) {
        return Cross(Vec(p, q), Vec(p, r)) > 0;
    }

    // Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
    static bool Meet(int[] p, int[] q, int[] r, int[] s) {
        return Left(p, q, r) != Left(p, q, s) && Left(r, s, p) != Left(r, s, q);
    }

    static void Main() {
        int[] x = Array.ConvertAll(Console.In.ReadToEnd().Split(new char[0], StringSplitOptions.RemoveEmptyEntries), int.Parse);
        int[] a = { x[0], x[1] }, b = { x[2], x[3] }, c = { x[4], x[5] }, d = { x[6], x[7] };
        int[] ab = Vec(a, b), bc = Vec(b, c), cd = Vec(c, d), da = Vec(d, a);
        int par = (Cross(ab, cd) == 0 ? 1 : 0) + (Cross(bc, da) == 0 ? 1 : 0);
        bool eq = Dot(ab, ab) == Dot(bc, bc), rt = Dot(ab, bc) == 0;
        string ans;
        if (Meet(a, b, c, d) || Meet(b, c, d, a))
            ans = "self-intersecting polyline";
        else if (!Meet(a, c, b, d))
            ans = "non-convex polygon";
        else if (par == 0)
            ans = "convex polygon";
        else if (par == 1)
            ans = "trapezoid";
        else if (eq && rt)
            ans = "square";
        else if (eq)
            ans = "rhombus";
        else if (rt)
            ans = "rectangle";
        else
            ans = "parallelogram";
        Console.WriteLine(ans);
    }
}
