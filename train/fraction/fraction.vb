Imports System
Imports System.Collections.Generic

' Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
' Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
' Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
' Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
Module Program
    Sub Main()
        Dim n As Integer = Integer.Parse(Console.In.ReadToEnd().Trim())
        Dim r As Integer = 0
        While (r + 1) * (r + 1) <= n
            r += 1
        End While
        If r * r = n Then
            Console.WriteLine("[" & r & "]")
            Return
        End If
        Dim per As New List(Of Integer)
        Dim m As Integer = 0, d As Integer = 1, a As Integer = r
        While a <> 2 * r
            m = d * a - m
            d = (n - m * m) \ d
            a = (r + m) \ d
            per.Add(a)
        End While
        Console.WriteLine("[" & r & ";(" & String.Join(",", per) & ")]")
    End Sub
End Module
