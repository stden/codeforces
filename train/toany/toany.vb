' Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
' Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — Long.
' Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
Imports System
Imports System.Text

Module Program
    Sub Main()
        Const DIG As String = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        Dim t() As String = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim ans As New StringBuilder()
        For i As Integer = 0 To t.Length - 2 Step 2
            Dim n As Long = Long.Parse(t(i)), b As Long = Long.Parse(t(i + 1))
            Dim s As String = ""
            Do
                s = DIG(CInt(n Mod b)) & s
                n \= b
            Loop While n > 0
            ans.AppendLine(s)
        Next
        Console.Write(ans)
    End Sub
End Module
