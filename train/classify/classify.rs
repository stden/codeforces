// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
use std::io;

type P = (i32, i32); // точка или вектор (x, y)

// Вектор из точки p в точку q.
fn vec(p: P, q: P) -> P {
    (q.0 - p.0, q.1 - p.1)
}

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
fn cross(u: P, v: P) -> i32 {
    u.0 * v.1 - u.1 * v.0
}

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
fn dot(u: P, v: P) -> i32 {
    u.0 * v.0 + u.1 * v.1
}

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
fn left(p: P, q: P, r: P) -> bool {
    cross(vec(p, q), vec(p, r)) > 0
}

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
fn meet(p: P, q: P, r: P, s: P) -> bool {
    left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q)
}

fn main() {
    let s = io::read_to_string(io::stdin()).unwrap();
    let x: Vec<i32> = s
        .split_ascii_whitespace()
        .map(|t| t.parse().unwrap())
        .collect();
    let (a, b, c, d) = ((x[0], x[1]), (x[2], x[3]), (x[4], x[5]), (x[6], x[7]));
    let (ab, bc, cd, da) = (vec(a, b), vec(b, c), vec(c, d), vec(d, a));
    let par = (cross(ab, cd) == 0) as i32 + (cross(bc, da) == 0) as i32;
    let eq = dot(ab, ab) == dot(bc, bc);
    let rt = dot(ab, bc) == 0;
    let ans = if meet(a, b, c, d) || meet(b, c, d, a) {
        "self-intersecting polyline"
    } else if !meet(a, c, b, d) {
        "non-convex polygon"
    } else if par == 0 {
        "convex polygon"
    } else if par == 1 {
        "trapezoid"
    } else if eq && rt {
        "square"
    } else if eq {
        "rhombus"
    } else if rt {
        "rectangle"
    } else {
        "parallelogram"
    };
    println!("{}", ans);
}
