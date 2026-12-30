// Разбираем случаи от общего к частному, всё в целых числах.
// 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
// 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
// 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
//    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
//    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
// Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
// Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
open System

// Вектор из точки p в точку q.
let vec (px, py) (qx, qy) = (qx - px, qy - py)

// Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
let cross (ux, uy) (vx, vy) = ux * vy - uy * vx

// Скалярное произведение: 0 — векторы перпендикулярны; dot u u — квадрат длины.
let dot (ux, uy) (vx, vy) = ux * vx + uy * vy

// Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
let left p q r = cross (vec p q) (vec p r) > 0

// Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
let meet p q r s = left p q r <> left p q s && left r s p <> left r s q

[<EntryPoint>]
let main _ =
    let x =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let a, b, c, d = (x.[0], x.[1]), (x.[2], x.[3]), (x.[4], x.[5]), (x.[6], x.[7])
    let ab, bc, cd, da = vec a b, vec b c, vec c d, vec d a
    let par = (if cross ab cd = 0 then 1 else 0) + (if cross bc da = 0 then 1 else 0)
    let eq = dot ab ab = dot bc bc
    let rt = dot ab bc = 0
    let ans =
        if meet a b c d || meet b c d a then "self-intersecting polyline"
        elif not (meet a c b d) then "non-convex polygon"
        elif par = 0 then "convex polygon"
        elif par = 1 then "trapezoid"
        elif eq && rt then "square"
        elif eq then "rhombus"
        elif rt then "rectangle"
        else "parallelogram"
    printfn "%s" ans
    0
