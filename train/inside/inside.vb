Imports System
Imports System.Text

' Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
' Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
' Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
' между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
' снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
' или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
' Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
' Время O(N + K log N).
Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim v As Long() = Array.ConvertAll(s, Function(w) Long.Parse(w))
        Dim n As Integer = CInt(v(0))
        Dim x0 As Long = v(1), y0 As Long = v(2)
        Dim x(n - 1) As Long, y(n - 1) As Long
        For i As Integer = 0 To n - 1 ' координаты вершин относительно p0
            x(i) = v(1 + 2 * i) - x0
            y(i) = v(2 + 2 * i) - y0
        Next
        If x(1) * y(2) - y(1) * x(2) < 0 Then ' обход по часовой стрелке: разворачиваем, p0 остаётся первой
            Array.Reverse(x, 1, n - 1)
            Array.Reverse(y, 1, n - 1)
        End If
        Dim k As Integer = CInt(v(2 * n + 1))
        Dim ans As New StringBuilder()
        For t As Integer = 0 To k - 1
            Dim a As Long = v(2 * n + 2 + 2 * t) - x0 ' q относительно p0
            Dim b As Long = v(2 * n + 3 + 2 * t) - y0
            Dim c1 As Long = x(1) * b - y(1) * a ' > 0: q левее луча p0→p1
            Dim c2 As Long = x(n - 1) * b - y(n - 1) * a ' < 0: q правее луча p0→p[n-1]
            If c1 < 0 OrElse c2 > 0 Then
                ans.AppendLine("OUTSIDE")
                Continue For
            End If
            Dim lo As Integer = 1, hi As Integer = n - 1
            While hi - lo > 1
                Dim mid As Integer = (lo + hi) \ 2
                If x(mid) * b - y(mid) * a >= 0 Then lo = mid Else hi = mid
            End While
            Dim c As Long = (x(hi) - x(lo)) * (b - y(lo)) - (y(hi) - y(lo)) * (a - x(lo))
            If c < 0 Then
                ans.AppendLine("OUTSIDE")
            ElseIf c = 0 OrElse c1 = 0 OrElse c2 = 0 Then
                ans.AppendLine("BORDER")
            Else
                ans.AppendLine("INSIDE")
            End If
        Next
        Console.Write(ans)
    End Sub
End Module
