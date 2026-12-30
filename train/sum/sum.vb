Imports System

' Идея: числа и их сумма доходят до 2^63 - 1. В Integer (до 2^31 - 1) они не помещаются,
' а 64-битный знаковый Long вмещает ровно до 2^63 - 1, поэтому складываем в нём
' без переполнения. Время O(1), память O(1).
Module Program
    Sub Main()
        Dim nums As String() = Console.In.ReadToEnd().Split(New Char() {}, StringSplitOptions.RemoveEmptyEntries)
        Console.WriteLine(Long.Parse(nums(0)) + Long.Parse(nums(1)))
    End Sub
End Module
