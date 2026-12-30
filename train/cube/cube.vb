' Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
' Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
' f(v) — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
' Сложность O(2^N * N), память O(2^N).
Imports System

Module Program
    Sub Main()
        Dim nums() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(nums(0))
        Dim m As Integer = 1 << n
        Dim c(m - 1), f(m - 1) As Integer
        For v As Integer = 0 To m - 1
            c(v) = Integer.Parse(nums(1 + v))
        Next
        f(0) = c(0)
        For v As Integer = 1 To m - 1
            Dim best As Integer = 0
            For j As Integer = 0 To n - 1
                ' And слабее, чем <>, поэтому (v And (1 << j)) берём в скобки.
                If (v And (1 << j)) <> 0 Then best = Math.Max(best, f(v Xor (1 << j)))
            Next
            f(v) = c(v) + best
        Next
        Console.WriteLine(f(m - 1))
    End Sub
End Module
