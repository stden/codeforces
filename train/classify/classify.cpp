// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
#include <iostream>
using namespace std;

struct pt {
    int x, y;
};

// Вектор из точки p в точку q.
pt vec(pt p, pt q) {
    pt v = {q.x - p.x, q.y - p.y};
    return v;
}

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
int cross(pt u, pt v) {
    return u.x * v.y - u.y * v.x;
}

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
int dot(pt u, pt v) {
    return u.x * v.x + u.y * v.y;
}

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
bool left(pt p, pt q, pt r) {
    return cross(vec(p, q), vec(p, r)) > 0;
}

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
bool meet(pt p, pt q, pt r, pt s) {
    return left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q);
}

int main() {
    pt a, b, c, d;
    cin >> a.x >> a.y >> b.x >> b.y >> c.x >> c.y >> d.x >> d.y;
    pt ab = vec(a, b), bc = vec(b, c), cd = vec(c, d), da = vec(d, a);
    int par = (cross(ab, cd) == 0) + (cross(bc, da) == 0);
    bool eq = dot(ab, ab) == dot(bc, bc), rt = dot(ab, bc) == 0;
    if (meet(a, b, c, d) || meet(b, c, d, a))
        cout << "self-intersecting polyline\n";
    else if (!meet(a, c, b, d))
        cout << "non-convex polygon\n";
    else if (par == 0)
        cout << "convex polygon\n";
    else if (par == 1)
        cout << "trapezoid\n";
    else if (eq && rt)
        cout << "square\n";
    else if (eq)
        cout << "rhombus\n";
    else if (rt)
        cout << "rectangle\n";
    else
        cout << "parallelogram\n";
    return 0;
}
