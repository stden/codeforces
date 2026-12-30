' Разбираем случаи от общего к частному, всё в целых числах.
' 1. Ломаная самопересекающаяся, если пересекаются стороны AB и CD или стороны BC и DA.
' 2. Без самопересечений четырёхугольник выпуклый, если и только если пересекаются диагонали AC и BD.
' 3. У выпуклого считаем пары параллельных противоположных сторон: 0 — выпуклый, 1 — трапеция,
'    2 — параллелограмм. У него противоположные стороны равны, а соседние углы дают в сумме 180°,
'    поэтому квадрат, ромб и прямоугольник различаем по |AB| = |BC| и прямому углу B.
' Параллельность — косое произведение 0, перпендикулярность — скалярное 0, длины — в квадратах.
' Числа до 80 000 по модулю: 16-битного целого мало, 32-битного хватает. Время O(1).
Imports System

Module Program
    ' Вектор из точки p в точку q; точка и вектор — массивы {x, y}.
    Function Vec(p As Integer(), q As Integer()) As Integer()
        Return New Integer() {q(0) - p(0), q(1) - p(1)}
    End Function

    ' Косое произведение: 0 — векторы параллельны, знак — в какую сторону поворот от u к v.
    Function Cross(u As Integer(), v As Integer()) As Integer
        Return u(0) * v(1) - u(1) * v(0)
    End Function

    ' Скалярное произведение: 0 — векторы перпендикулярны; Dot(u, u) — квадрат длины.
    Function Dot(u As Integer(), v As Integer()) As Integer
        Return u(0) * v(0) + u(1) * v(1)
    End Function

    ' Точка r слева от прямой pq (на самой прямой её нет: никакие три точки не на одной прямой).
    Function Left(p As Integer(), q As Integer(), r As Integer()) As Boolean
        Return Cross(Vec(p, q), Vec(p, r)) > 0
    End Function

    ' Отрезки pq и rs пересекаются: r и s по разные стороны от прямой pq, а p и q — от прямой rs.
    Function Meet(p As Integer(), q As Integer(), r As Integer(), s As Integer()) As Boolean
        Return Left(p, q, r) <> Left(p, q, s) AndAlso Left(r, s, p) <> Left(r, s, q)
    End Function

    Sub Main()
        Dim t As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim x As Integer() = Array.ConvertAll(t, Function(s) Integer.Parse(s))
        Dim a As Integer() = {x(0), x(1)}, b As Integer() = {x(2), x(3)}
        Dim c As Integer() = {x(4), x(5)}, d As Integer() = {x(6), x(7)}
        Dim ab As Integer() = Vec(a, b), bc As Integer() = Vec(b, c)
        Dim cd As Integer() = Vec(c, d), da As Integer() = Vec(d, a)
        Dim par As Integer = If(Cross(ab, cd) = 0, 1, 0) + If(Cross(bc, da) = 0, 1, 0)
        Dim eq As Boolean = (Dot(ab, ab) = Dot(bc, bc))
        Dim rt As Boolean = (Dot(ab, bc) = 0)
        Dim ans As String
        If Meet(a, b, c, d) OrElse Meet(b, c, d, a) Then
            ans = "self-intersecting polyline"
        ElseIf Not Meet(a, c, b, d) Then
            ans = "non-convex polygon"
        ElseIf par = 0 Then
            ans = "convex polygon"
        ElseIf par = 1 Then
            ans = "trapezoid"
        ElseIf eq AndAlso rt Then
            ans = "square"
        ElseIf eq Then
            ans = "rhombus"
        ElseIf rt Then
            ans = "rectangle"
        Else
            ans = "parallelogram"
        End If
        Console.WriteLine(ans)
    End Sub
End Module
