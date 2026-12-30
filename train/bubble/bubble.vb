' Сортируем встроенной сортировкой Array.Sort: O(n log n). Пузырёк из условия делает до
' n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но Array.Sort короче и быстрее.
' Числа до 10^9 помещаются в 32-битный Integer.
Imports System

Module Program
    Sub Main()
        Dim nums() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(nums(0))
        Dim a(n - 1) As Integer
        For i As Integer = 0 To n - 1
            a(i) = Integer.Parse(nums(1 + i))
        Next
        Array.Sort(a)
        Console.WriteLine(String.Join(" ", a))
    End Sub
End Module
