// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
import std.stdio;

alias P = int[2]; // точка или вектор (x, y)

// Вектор из точки p в точку q.
P vec(P p, P q) {
    return [q[0] - p[0], q[1] - p[1]];
}

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
int cross(P u, P v) {
    return u[0] * v[1] - u[1] * v[0];
}

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
int dot(P u, P v) {
    return u[0] * v[0] + u[1] * v[1];
}

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
bool left(P p, P q, P r) {
    return cross(vec(p, q), vec(p, r)) > 0;
}

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
bool meet(P p, P q, P r, P s) {
    return left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q);
}

void main() {
    P a, b, c, d;
    readf(" %d %d %d %d %d %d %d %d", &a[0], &a[1], &b[0], &b[1], &c[0], &c[1], &d[0], &d[1]);
    P ab = vec(a, b), bc = vec(b, c), cd = vec(c, d), da = vec(d, a);
    int par = (cross(ab, cd) == 0) + (cross(bc, da) == 0);
    bool eq = dot(ab, ab) == dot(bc, bc), rt = dot(ab, bc) == 0;
    if (meet(a, b, c, d) || meet(b, c, d, a))
        writeln("self-intersecting polyline");
    else if (!meet(a, c, b, d))
        writeln("non-convex polygon");
    else if (par == 0)
        writeln("convex polygon");
    else if (par == 1)
        writeln("trapezoid");
    else if (eq && rt)
        writeln("square");
    else if (eq)
        writeln("rhombus");
    else if (rt)
        writeln("rectangle");
    else
        writeln("parallelogram");
}
