(* Разбираем случаи от общего к частному, всё в целых числах.
   1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
   2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
   3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
      2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
      поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
   Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
   Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1). *)

(* Вектор из точки p в точку q; точка и вектор — пары (x, y). *)
let vec (px, py) (qx, qy) = (qx - px, qy - py)

(* Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v. *)
let cross (ux, uy) (vx, vy) = ux * vy - uy * vx

(* Скалярное произведение: 0 — векторы перпендикулярны; dot u u — квадрат длины. *)
let dot (ux, uy) (vx, vy) = ux * vx + uy * vy

(* Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой). *)
let left p q r = cross (vec p q) (vec p r) > 0

(* Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs. *)
let meet p q r s = left p q r <> left p q s && left r s p <> left r s q

let () =
  let point () = Scanf.scanf " %d %d" (fun x y -> (x, y)) in
  let a = point () in
  let b = point () in
  let c = point () in
  let d = point () in
  let ab, bc, cd, da = vec a b, vec b c, vec c d, vec d a in
  let par = (if cross ab cd = 0 then 1 else 0) + (if cross bc da = 0 then 1 else 0) in
  let eq = dot ab ab = dot bc bc in
  let rt = dot ab bc = 0 in
  print_endline
    (if meet a b c d || meet b c d a then "self-intersecting polyline"
     else if not (meet a c b d) then "non-convex polygon"
     else if par = 0 then "convex polygon"
     else if par = 1 then "trapezoid"
     else if eq && rt then "square"
     else if eq then "rhombus"
     else if rt then "rectangle"
     else "parallelogram")
