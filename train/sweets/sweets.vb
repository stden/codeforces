' Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
' вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
' При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
' и k раз умножаем его на короткое число с переносом. Время O(k * число цифр).
Imports System
Imports System.Text

Module Program
    Sub Main()
        Dim s() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim n As Integer = Integer.Parse(s(0)), m As Integer = Integer.Parse(s(1))
        Dim d(199) As Integer ' цифры ответа, младшая первая
        Dim cnt As Integer = 1 ' сколько цифр
        d(0) = 1
        For i As Integer = 0 To Math.Min(n, m) - 1
            Dim c As Integer = 0 ' перенос
            For j As Integer = 0 To cnt - 1
                c += d(j) * (n - i)
                d(j) = c Mod 10
                c \= 10
            Next
            While c > 0
                d(cnt) = c Mod 10
                cnt += 1
                c \= 10
            End While
        Next
        Dim ans As New StringBuilder()
        For j As Integer = cnt - 1 To 0 Step -1
            ans.Append(d(j))
        Next
        Console.WriteLine(ans)
    End Sub
End Module
