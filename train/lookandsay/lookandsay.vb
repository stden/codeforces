Imports System
Imports System.Text

Module Program
    Sub Main()
        Dim tok As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Dim s As String = tok(0)
        Dim n As Integer = Integer.Parse(tok(1))
        ' Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
        ' и для каждой группы пишем её длину, затем саму цифру.
        ' Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
        ' Сложность O(суммарной длины всех членов).
        Console.WriteLine(s)
        For k As Integer = 2 To n
            Dim t As New StringBuilder()
            Dim i As Integer = 0
            While i < s.Length
                Dim j As Integer = i
                While j < s.Length AndAlso s(j) = s(i)
                    j += 1
                End While
                t.Append(j - i).Append(s(i)) ' группа s[i..j-1]: длина и цифра
                i = j
            End While
            s = t.ToString()
            Console.WriteLine(s)
        Next
    End Sub
End Module
