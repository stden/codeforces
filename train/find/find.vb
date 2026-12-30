' Идея: кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
' в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
' n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
Imports System
Imports System.Collections.Generic
Imports System.Text

Module Program
    Sub Main()
        Dim nums() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(nums(0))
        Dim s As New HashSet(Of Integer)()
        For i As Integer = 2 To n + 1
            s.Add(Integer.Parse(nums(i)))
        Next
        Dim ans As New StringBuilder()
        For i As Integer = n + 2 To nums.Length - 1
            ans.AppendLine(If(s.Contains(Integer.Parse(nums(i))), "YES", "NO"))
        Next
        Console.Write(ans)
    End Sub
End Module
