' Числа не больше 1000, поэтому сортируем подсчётом: cnt(v) — сколько раз
' встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt(v) раз.
' Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
Imports System
Imports System.Collections.Generic
Imports System.IO

Module Program
    Sub Main()
        Dim nums() As String = File.ReadAllText("sort.in").Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(nums(0))
        Dim cnt(1000) As Integer
        For i As Integer = 1 To n
            cnt(Integer.Parse(nums(i))) += 1
        Next
        Dim ans As New List(Of String)
        For v As Integer = 1 To 1000
            For k As Integer = 1 To cnt(v)
                ans.Add(v.ToString())
            Next
        Next
        File.WriteAllText("sort.out", String.Join(" ", ans) & Environment.NewLine)
    End Sub
End Module
