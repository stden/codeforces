Imports System

' Идея: обмен и действие 2 не меняют произведение a * b, а действие 3 делит его на d * d.
' Значит, не меняется s — произведение a * b без квадратов (a * b = s * m * m, где s
' не делится на квадрат простого). У любой пары, которую можно получить, x * y тоже
' равно s * m * m для какого-то m, то есть x * y >= s, поэтому пары меньше (1, s)
' не бывает. А получить её можно: Алиса делит a на d = a, выходит (1, a * b); квадрат
' d * d убираем так: обмен, Алиса делит своё число на d, оба делят на d, снова обмен.
' Чтобы не раскладывать a * b до 10^18, сначала делим a и b на g = НОД(a, b): квадрат g * g
' ответ не меняет, а у a / g и b / g нет общих простых, и каждое освобождаем от квадратов
' отдельно, перебирая делители до корня.
' Время O(sqrt(a) + sqrt(b)), память O(1). Все числа, кроме ответа, помещаются в Integer
' (p * p <= 31623 * 31623 < 2^31), а ответ бывает почти 10^18: умножаем в Long.
Module Program
    Function Gcd(a As Integer, b As Integer) As Integer
        If b = 0 Then Return a
        Return Gcd(b, a Mod b)
    End Function

    ' x без квадратов: произведение простых, которые входят в x в нечётной степени.
    Function Free(x As Integer) As Integer
        Dim r As Integer = 1, p As Integer = 2
        While p * p <= x
            Dim k As Integer = 0
            While x Mod p = 0
                x \= p
                k += 1
            End While
            If k Mod 2 = 1 Then r *= p
            p += 1
        End While
        Return r * x ' оставшийся x — это 1 или простое число в первой степени
    End Function

    Sub Main()
        Dim s As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim a As Integer = Integer.Parse(s(0)), b As Integer = Integer.Parse(s(1))
        Dim g As Integer = Gcd(a, b)
        Console.WriteLine("1 " & CLng(Free(a \ g)) * Free(b \ g))
    End Sub
End Module
