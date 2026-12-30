Imports System
Imports System.Globalization

' Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
' (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
' они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
' до 5*10^14 (Long), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
' Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
' иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
' Время O(1), память O(1).
Module Program
    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim inv As CultureInfo = CultureInfo.InvariantCulture
        Dim a As Long = CLng(Math.Round(Double.Parse(s(0), inv) * 1000))
        Dim b As Long = CLng(Math.Round(Double.Parse(s(1), inv) * 1000))
        Dim c As Long = CLng(Math.Round(Double.Parse(s(2), inv) * 1000))
        Dim d As Long = b * b - 4 * a * c
        If a = 0 AndAlso b = 0 Then
            Console.WriteLine(If(c = 0, "-1", "0"))
        ElseIf a = 0 Then
            Console.WriteLine("1 " & (-c / b).ToString("F10", inv))
        ElseIf d < 0 Then
            Console.WriteLine("0")
        ElseIf d = 0 Then
            Console.WriteLine("1 " & (-b / (2 * a)).ToString("F10", inv))
        Else
            Dim x1 As Double = (-b - Math.Sqrt(d)) / (2 * a)
            Dim x2 As Double = (-b + Math.Sqrt(d)) / (2 * a)
            Console.WriteLine("2 " & Math.Min(x1, x2).ToString("F10", inv) & " " & Math.Max(x1, x2).ToString("F10", inv))
        End If
    End Sub
End Module
