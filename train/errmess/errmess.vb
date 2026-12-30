Imports System
Imports System.Collections.Generic

' Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
' то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
' допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
' другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
' на позиции n + 1. Время O(n), память O(n).
Module Program
    Sub Main()
        Dim s As String = Console.In.ReadToEnd().Trim()
        Dim st As New Stack(Of String)
        st.Push("END")
        For i As Integer = 0 To s.Length
            Dim c As String = If(i < s.Length, s.Substring(i, 1), "END")
            If c = "(" Then
                st.Push("|")
            ElseIf c <> st.Peek() Then
                Console.WriteLine("at position {0}: expected ( or {1}, found {2}", i + 1, st.Peek(), c)
                Return
            ElseIf c = "|" Then
                st.Pop()
                st.Push(")")
            Else
                st.Pop()
            End If
        Next
        Console.WriteLine("correct, length = {0}", s.Length)
    End Sub
End Module
