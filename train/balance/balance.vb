Imports System

' Запишем w в уравновешенной троичной системе (цифры -1, 0, 1). От лёгкой гирьки
' к тяжёлым смотрим на остаток w от деления на 3: 1 — гирька на правую чашу, предмету
' остаётся w - 1; 2 — гирька на левую чашу к предмету, там уже w + 1; 0 — гирька не нужна.
' Теперь w делится на 3: делим и берём следующую гирьку, она в 3 раза тяжелее.
' Время O(log w), не больше 20 шагов; хватит 32-битного целого: w + 1 < 2^31.
Module Program
    Sub Main()
        Dim w As Integer = Integer.Parse(Console.In.ReadToEnd().Trim())
        Dim left As String = "", right As String = ""
        Dim k As Integer = 1
        While w > 0
            If w Mod 3 = 1 Then
                right &= k & " "
                w -= 1
            ElseIf w Mod 3 = 2 Then
                left &= k & " "
                w += 1
            End If
            w \= 3
            k += 1
        End While
        Console.WriteLine(left)
        Console.WriteLine(right)
    End Sub
End Module
