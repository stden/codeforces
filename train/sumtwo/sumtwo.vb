' Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
' Если a(i) + a(j) < x, то a(i) мало даже с самым большим из оставшихся — сдвигаем i.
' Если a(i) + a(j) > x, то a(j) велико даже с самым маленьким — сдвигаем j.
' Индексы могут совпадать (x = a(i) + a(i)), поэтому цикл идёт, пока i <= j.
' AndAlso не вычисляет a(i) + a(j), когда i > j (иначе выход за границы массива).
' Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы Integer, поэтому Long.
Imports System

Module Program
    Sub Main()
        Dim s() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(s(0))
        Dim x As Long = Long.Parse(s(1))
        Dim a(n - 1) As Long
        For k As Integer = 0 To n - 1
            a(k) = Long.Parse(s(2 + k))
        Next
        Dim i As Integer = 0, j As Integer = n - 1
        While i <= j AndAlso a(i) + a(j) <> x
            If a(i) + a(j) < x Then
                i += 1
            Else
                j -= 1
            End If
        End While
        Console.WriteLine(If(i <= j, "YES", "NO"))
    End Sub
End Module
