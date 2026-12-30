Imports System
Imports System.Globalization

' Идея: числа вроде 0.1 хранятся в двоичной записи неточно, поэтому a + b == c может
' не выполниться для верного равенства (0.1 + 0.2 != 0.3). Сравниваем |a + b - c| с eps.
' Знаков после точки не больше 7: если a + b != c, то |a + b - c| >= 10^-7, а погрешность
' double для чисел до 1000 — около 10^-12. Поэтому eps = 10^-8 надёжно разделяет случаи.
' Время O(1), память O(1).
Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        ' InvariantCulture: в дробях точка, а в русской локали Parse ждёт запятую.
        Dim a As Double = Double.Parse(s(0), CultureInfo.InvariantCulture)
        Dim b As Double = Double.Parse(s(1), CultureInfo.InvariantCulture)
        Dim c As Double = Double.Parse(s(2), CultureInfo.InvariantCulture)
        Console.WriteLine(If(Math.Abs(a + b - c) < 1E-8, "YES", "NO"))
    End Sub
End Module
