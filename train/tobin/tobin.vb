Imports System
Imports System.Text

' Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; для n = 0 ответ "0".
' В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в Long, поэтому ULong,
' а литералы 2UL — чтобы деление шло в ULong. Время O(T * log N).
Module Program
    Sub Main()
        Dim nums() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim t As Integer = Integer.Parse(nums(0))
        Dim ans As New StringBuilder()
        For i As Integer = 1 To t
            Dim n As ULong = ULong.Parse(nums(i))
            Dim s As String = ""
            Do
                s = (n Mod 2UL) & s
                n \= 2UL
            Loop While n > 0UL
            ans.AppendLine(s)
        Next
        Console.Write(ans.ToString())
    End Sub
End Module
