Imports System

' Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
' За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
' для чисел до 10^18 — не больше сотни. Такие числа не помещаются в Integer, поэтому Long.
Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim a As Long = Long.Parse(s(0)), b As Long = Long.Parse(s(1))
        While b > 0
            Dim r As Long = a Mod b
            a = b
            b = r
        End While
        Console.WriteLine(a)
    End Sub
End Module
