Imports System
Imports Microsoft.VisualBasic

' Идея: Console.ReadLine читает строку целиком вместе с пробелами (без перевода строки),
' StrReverse берёт её символы от последнего к первому.
' Время O(n), память O(n), n — длина строки.
Module Program
    Sub Main()
        Console.WriteLine(StrReverse(Console.ReadLine()))
    End Sub
End Module
