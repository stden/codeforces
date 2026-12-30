// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
import java.util.Scanner;

public class Main {
    // Вектор из точки p в точку q; точка и вектор — массивы {x, y}.
    static int[] vec(int[] p, int[] q) {
        return new int[] {q[0] - p[0], q[1] - p[1]};
    }

    // Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
    static int cross(int[] u, int[] v) {
        return u[0] * v[1] - u[1] * v[0];
    }

    // Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
    static int dot(int[] u, int[] v) {
        return u[0] * v[0] + u[1] * v[1];
    }

    // Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
    static boolean left(int[] p, int[] q, int[] r) {
        return cross(vec(p, q), vec(p, r)) > 0;
    }

    // Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
    static boolean meet(int[] p, int[] q, int[] r, int[] s) {
        return left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] a = {sc.nextInt(), sc.nextInt()}, b = {sc.nextInt(), sc.nextInt()};
        int[] c = {sc.nextInt(), sc.nextInt()}, d = {sc.nextInt(), sc.nextInt()};
        int[] ab = vec(a, b), bc = vec(b, c), cd = vec(c, d), da = vec(d, a);
        int par = (cross(ab, cd) == 0 ? 1 : 0) + (cross(bc, da) == 0 ? 1 : 0);
        boolean eq = dot(ab, ab) == dot(bc, bc), rt = dot(ab, bc) == 0;
        String ans;
        if (meet(a, b, c, d) || meet(b, c, d, a))
            ans = "self-intersecting polyline";
        else if (!meet(a, c, b, d))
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
        System.out.println(ans);
    }
}
