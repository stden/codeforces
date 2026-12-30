' Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
' в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
' произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
' на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
' если встретились повороты в обе стороны. Время O(n), память O(n).
Imports System
Imports System.IO

Module Program
    Sub Main()
        Dim nums() As String = File.ReadAllText("polygon.in").Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(nums(0))
        Dim x(n - 1) As Long, y(n - 1) As Long
        For i As Integer = 0 To n - 1
            x(i) = Long.Parse(nums(1 + 2 * i))
            y(i) = Long.Parse(nums(2 + 2 * i))
        Next
        Dim left As Boolean = False, right As Boolean = False
        For i As Integer = 0 To n - 1
            Dim j As Integer = (i + 1) Mod n, k As Integer = (i + 2) Mod n
            ' Векторное произведение рёбер i->j и j->k: поворот в вершине j.
            Dim cr As Long = (x(j) - x(i)) * (y(k) - y(j)) - (y(j) - y(i)) * (x(k) - x(j))
            If cr > 0 Then left = True
            If cr < 0 Then right = True
        Next
        File.WriteAllText("polygon.out", If(left And right, "NO", "YES") & Environment.NewLine)
    End Sub
End Module
