-- Разбираем случаи от общего к частному, всё в целых числах.
-- 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
-- 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
-- 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
--    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
--    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
-- Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
-- Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).

type P = (Int, Int) -- точка или вектор (x, y)

-- Вектор из точки p в точку q.
vec :: P -> P -> P
vec (px, py) (qx, qy) = (qx - px, qy - py)

-- Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
cross :: P -> P -> Int
cross (ux, uy) (vx, vy) = ux * vy - uy * vx

-- Скалярное произведение: 0 — векторы перпендикулярны; dot u u — квадрат длины.
dot :: P -> P -> Int
dot (ux, uy) (vx, vy) = ux * vx + uy * vy

-- Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
left :: P -> P -> P -> Bool
left p q r = cross (vec p q) (vec p r) > 0

-- Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
meet :: P -> P -> P -> P -> Bool
meet p q r s = left p q r /= left p q s && left r s p /= left r s q

-- Класс четырёхугольника ABCD.
kind :: P -> P -> P -> P -> String
kind a b c d
  | meet a b c d || meet b c d a = "self-intersecting polyline"
  | not (meet a c b d) = "non-convex polygon"
  | par == 0 = "convex polygon"
  | par == 1 = "trapezoid"
  | eq && rt = "square"
  | eq = "rhombus"
  | rt = "rectangle"
  | otherwise = "parallelogram"
  where
    (ab, bc, cd, da) = (vec a b, vec b c, vec c d, vec d a)
    par = length (filter (== 0) [cross ab cd, cross bc da])
    eq = dot ab ab == dot bc bc
    rt = dot ab bc == 0

main :: IO ()
main = do
  [ax, ay, bx, by, cx, cy, dx, dy] <- fmap (map read . words) getContents
  putStrLn (kind (ax, ay) (bx, by) (cx, cy) (dx, dy))
