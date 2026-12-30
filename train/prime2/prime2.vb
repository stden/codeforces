' Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
' то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
' Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
' Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
' d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^31 и помещается в Integer.
Imports System
Imports System.IO

Module Program
    Sub Main()
        Dim p As Integer = Integer.Parse(File.ReadAllText("prime2.in").Trim())
        Dim d As Integer = 2
        While d * d <= p AndAlso p Mod d <> 0
            d += 1
        End While
        File.WriteAllText("prime2.out", If(p > 1 AndAlso d * d > p, "YES", "NO") & Environment.NewLine)
    End Sub
End Module
