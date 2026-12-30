// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).

package main

import "fmt"

// Вектор из точки p в точку q; точка и вектор — массивы {x, y}.
func vec(p, q [2]int) [2]int {
	return [2]int{q[0] - p[0], q[1] - p[1]}
}

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
func cross(u, v [2]int) int {
	return u[0]*v[1] - u[1]*v[0]
}

// Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
func dot(u, v [2]int) int {
	return u[0]*v[0] + u[1]*v[1]
}

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
func left(p, q, r [2]int) bool {
	return cross(vec(p, q), vec(p, r)) > 0
}

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
func meet(p, q, r, s [2]int) bool {
	return left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q)
}

func main() {
	var a, b, c, d [2]int
	fmt.Scan(&a[0], &a[1], &b[0], &b[1], &c[0], &c[1], &d[0], &d[1])
	ab, bc, cd, da := vec(a, b), vec(b, c), vec(c, d), vec(d, a)
	par := 0
	if cross(ab, cd) == 0 {
		par++
	}
	if cross(bc, da) == 0 {
		par++
	}
	eq, rt := dot(ab, ab) == dot(bc, bc), dot(ab, bc) == 0
	switch {
	case meet(a, b, c, d) || meet(b, c, d, a):
		fmt.Println("self-intersecting polyline")
	case !meet(a, c, b, d):
		fmt.Println("non-convex polygon")
	case par == 0:
		fmt.Println("convex polygon")
	case par == 1:
		fmt.Println("trapezoid")
	case eq && rt:
		fmt.Println("square")
	case eq:
		fmt.Println("rhombus")
	case rt:
		fmt.Println("rectangle")
	default:
		fmt.Println("parallelogram")
	}
}
