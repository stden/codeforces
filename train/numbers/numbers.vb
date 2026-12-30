' Если A*X + B*Y = 1, то и (X + B, Y - A) — решение, поэтому X достаточно искать
' среди 0, 1, ..., B - 1. Тогда Y = (1 - A*X) / B и |Y| <= A <= 100, так что
' ограничение |X|, |Y| <= 10 000 выполнено. Такое X есть ровно тогда, когда
' НОД(A, B) = 1, иначе остаётся ответ «0 0». Сложность O(B).
' При X >= 1 число 1 - A*X < 0, и остаток от деления на B бывает отрицательным.
' Это не мешает: остаток сравниваем только с нулём, а делим лишь нацело (оператор \).
Imports System

Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim a As Integer = Integer.Parse(s(0)), b As Integer = Integer.Parse(s(1))
        Dim x As Integer = 0, y As Integer = 0
        For i As Integer = 0 To b - 1
            If (1 - a * i) Mod b = 0 Then
                x = i
                y = (1 - a * i) \ b
                Exit For
            End If
        Next
        Console.WriteLine(x & " " & y)
    End Sub
End Module
