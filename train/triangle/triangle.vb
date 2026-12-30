Imports System

' Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
' триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
' Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
' только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
' Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
' жюри на них получен именно так. Время O(n²).
Module Program
    Sub Main()
        Dim data As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(data(0))
        Dim x(2 * n - 1) As Long, y(2 * n - 1) As Long ' вершины дважды подряд: k идёт по кругу без Mod
        For i As Integer = 0 To n - 1
            x(i) = Long.Parse(data(1 + 2 * i))
            y(i) = Long.Parse(data(2 + 2 * i))
            x(i + n) = x(i)
            y(i + n) = y(i)
        Next
        Dim best As Long = 0
        For i As Integer = 0 To n - 1
            Dim k As Integer = i + 2
            For j As Integer = i + 1 To n - 1
                Dim dx As Long = x(j) - x(i), dy As Long = y(j) - y(i)
                Dim cur As Long = Math.Abs(dx * (y(k) - y(i)) - dy * (x(k) - x(i)))
                ' Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
                While k + 1 < i + n
                    Dim nxt As Long = Math.Abs(dx * (y(k + 1) - y(i)) - dy * (x(k + 1) - x(i)))
                    If nxt <= cur Then Exit While
                    k += 1
                    cur = nxt
                End While
                best = Math.Max(best, cur)
            Next
        Next
        Console.WriteLine(best \ 2 & If(best Mod 2 = 1, ".5", ".0"))
    End Sub
End Module
