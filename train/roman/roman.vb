Imports System
Imports System.Text

' Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
' дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
' пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
' цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
' Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
Module Program
    Sub Main()
        Dim v As Integer() = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1}
        Dim r As String() = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"}
        Dim nums As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim t As Integer = Integer.Parse(nums(0))
        Dim ans As New StringBuilder()
        For k As Integer = 1 To t
            Dim n As Integer = Integer.Parse(nums(k))
            For i As Integer = 0 To 12
                While n >= v(i)
                    ans.Append(r(i))
                    n -= v(i)
                End While
            Next
            ans.AppendLine()
        Next
        Console.Write(ans)
    End Sub
End Module
