' Решето Эратосфена: s(k) = True, пока число k не вычеркнуто как составное; 0 и 1 не простые.
' Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
' меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
' Время O(N log log N), память O(N).
Imports System
Imports System.Collections.Generic

Module Program
    Sub Main()
        Dim n As Integer = Integer.Parse(Console.ReadLine())
        Dim s(n) As Boolean
        For k As Integer = 2 To n
            s(k) = True
        Next
        Dim i As Integer = 2
        While i * i <= n
            If s(i) Then
                For j As Integer = i * i To n Step i
                    s(j) = False
                Next
            End If
            i += 1
        End While
        Dim ans As New List(Of Integer)
        For k As Integer = 2 To n
            If s(k) Then ans.Add(k)
        Next
        Console.WriteLine(String.Join(" ", ans))
    End Sub
End Module
