# Разбираем случаи от общего к частному, всё в целых числах.
# 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
# 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
# 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
#    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
#    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
# Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
# Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).

# Вектор из точки p в точку q; точка и вектор — массивы [x, y].
def vec(p, q)
  [q[0] - p[0], q[1] - p[1]]
end

# Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
def cross(u, v)
  u[0] * v[1] - u[1] * v[0]
end

# Скалярное произведение: 0 — векторы перпендикулярны; dot(u, u) — квадрат длины.
def dot(u, v)
  u[0] * v[0] + u[1] * v[1]
end

# Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
def left(p, q, r)
  cross(vec(p, q), vec(p, r)) > 0
end

# Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
def meet(p, q, r, s)
  left(p, q, r) != left(p, q, s) && left(r, s, p) != left(r, s, q)
end

a, b, c, d = STDIN.read.split.map(&:to_i).each_slice(2).to_a
ab, bc, cd, da = vec(a, b), vec(b, c), vec(c, d), vec(d, a)
par = [cross(ab, cd), cross(bc, da)].count(0)
eq = dot(ab, ab) == dot(bc, bc)
rt = dot(ab, bc) == 0
ans = if meet(a, b, c, d) || meet(b, c, d, a) then "self-intersecting polyline"
      elsif !meet(a, c, b, d) then "non-convex polygon"
      elsif par == 0 then "convex polygon"
      elsif par == 1 then "trapezoid"
      elsif eq && rt then "square"
      elsif eq then "rhombus"
      elsif rt then "rectangle"
      else "parallelogram"
      end
puts ans
