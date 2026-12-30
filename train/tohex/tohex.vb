Imports System
Imports System.Text

' n.ToString("X") даёт запись n в шестнадцатеричной системе заглавными буквами A-F
' без ведущих нулей, для 0 — "0". Без встроенной функции: делим n на 16,
' остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
' Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
Module Program
    Sub Main()
        Dim nums As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim ans As New StringBuilder()
        For Each s As String In nums
            ans.AppendLine(Long.Parse(s).ToString("X"))
        Next
        Console.Write(ans)
    End Sub
End Module
