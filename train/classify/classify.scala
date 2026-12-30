// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
object Main {
  type P = Array[Int] // точка или вектор: массив (x, y)

  // Вектор из точки p в точку q.
  def vec(p: P, q: P): P = Array(q(0) - p(0), q(1) - p(1))

  // Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
  def cross(u: P, v: P): Int = u(0) * v(1) - u(1) * v(0)

  // Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
  def dot(u: P, v: P): Int = u(0) * v(0) + u(1) * v(1)

  // Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
  def left(p: P, q: P, r: P): Boolean = cross(vec(p, q), vec(p, r)) > 0

  // Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
  def meet(p: P, q: P, r: P, s: P): Boolean = left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q)

  def main(args: Array[String]): Unit = {
    val x = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val Array(a, b, c, d) = x.grouped(2).toArray
    val (ab, bc, cd, da) = (vec(a, b), vec(b, c), vec(c, d), vec(d, a))
    val par = Seq(cross(ab, cd), cross(bc, da)).count(_ == 0)
    val eq = dot(ab, ab) == dot(bc, bc)
    val rt = dot(ab, bc) == 0
    println(
      if (meet(a, b, c, d) || meet(b, c, d, a)) "self-intersecting polyline"
      else if (!meet(a, c, b, d)) "non-convex polygon"
      else if (par == 0) "convex polygon"
      else if (par == 1) "trapezoid"
      else if (eq && rt) "square"
      else if (eq) "rhombus"
      else if (rt) "rectangle"
      else "parallelogram")
  }
}
