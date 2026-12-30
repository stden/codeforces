Imports System
Imports System.Collections.Generic
Imports System.Text

' Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
' разложение получается ровно один раз. Очередное слагаемое пробуем от большего
' к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
' Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
Module Program
    Dim n As Integer
    Dim parts As New List(Of Integer)
    Dim ans As New StringBuilder()

    ' s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    Sub Gen(s As Integer, m As Integer)
        If s = 0 Then
            ans.AppendLine(n & " = " & String.Join(" + ", parts))
            Return
        End If
        For x As Integer = Math.Min(s, m) To 1 Step -1
            parts.Add(x)
            Gen(s - x, x)
            parts.RemoveAt(parts.Count - 1)
        Next
    End Sub

    Sub Main()
        n = Integer.Parse(Console.In.ReadToEnd().Trim())
        Gen(n, n)
        Console.Write(ans)
    End Sub
End Module
