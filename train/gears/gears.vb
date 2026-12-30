Imports System

' Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t Mod a(k) = b(k).
' Перебираем только моменты касания первой шестерёнки: b(0), b(0) + a(0), b(0) + 2 a(0), ...
' Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
' НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного Integer.
' Шагов не больше НОК(a) / a(0) <= 115 150. Время O(N * НОК(a) / a(0)), память O(N).
Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(s(0))
        Dim a(n - 1), b(n - 1) As Integer
        For i As Integer = 0 To n - 1
            a(i) = Integer.Parse(s(1 + i))
            b(i) = Integer.Parse(s(1 + n + i))
        Next
        ' Проверяем шестерёнки по очереди. Если k-я не подходит, берём следующий
        ' момент касания первой шестерёнки и проверяем всех заново.
        Dim t As Integer = b(0), k As Integer = 0
        Do While k < n
            If t Mod a(k) = b(k) Then
                k += 1
            Else
                t += a(0)
                k = 0
            End If
        Loop
        Console.WriteLine(t)
    End Sub
End Module
