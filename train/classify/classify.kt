// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).

// Вектор из точки p в точку q; точка и вектор — массивы {x, y}.
fun vec(p: IntArray, q: IntArray) = intArrayOf(q[0] - p[0], q[1] - p[1])

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
fun cross(u: IntArray, v: IntArray) = u[0] * v[1] - u[1] * v[0]

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
fun dot(u: IntArray, v: IntArray) = u[0] * v[0] + u[1] * v[1]

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
fun left(p: IntArray, q: IntArray, r: IntArray) = cross(vec(p, q), vec(p, r)) > 0

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
fun meet(p: IntArray, q: IntArray, r: IntArray, s: IntArray) =
    left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q)

fun main() {
    val x = System.`in`.bufferedReader().readText().split(Regex("\\s+")).filter { it.isNotEmpty() }.map { it.toInt() }
    val (a, b, c, d) = x.chunked(2).map { it.toIntArray() }
    val ab = vec(a, b)
    val bc = vec(b, c)
    val cd = vec(c, d)
    val da = vec(d, a)
    val par = listOf(cross(ab, cd), cross(bc, da)).count { it == 0 }
    val eq = dot(ab, ab) == dot(bc, bc)
    val rt = dot(ab, bc) == 0
    println(when {
        meet(a, b, c, d) || meet(b, c, d, a) -> "self-intersecting polyline"
        !meet(a, c, b, d) -> "non-convex polygon"
        par == 0 -> "convex polygon"
        par == 1 -> "trapezoid"
        eq && rt -> "square"
        eq -> "rhombus"
        rt -> "rectangle"
        else -> "parallelogram"
    })
}
