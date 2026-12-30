Imports System

' Числа Фибоначчи по определению: F_0 = F_1 = 1, каждое следующее — сумма двух предыдущих.
' Храним только два последних числа. Самое большое F_91 = 7540113804746346429 < 2^63,
' поэтому хватает типа Long. Цикл заканчивается на b = F_n, а F_(n+1) не считает:
' F_92 в Long уже не поместилось бы (VB проверяет переполнение и остановился бы с ошибкой).
' При n = 0 и n = 1 цикл не выполняется, ответ 1. Время O(n), память O(1).
Module Program
    Sub Main()
        Dim n As Integer = Integer.Parse(Console.ReadLine())
        Dim a As Long = 1, b As Long = 1 ' a = F_(i-1), b = F_i, начинаем с i = 1
        For i As Integer = 2 To n
            Dim c As Long = a + b
            a = b
            b = c
        Next
        Console.WriteLine(b)
    End Sub
End Module
