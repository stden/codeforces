// Идея: Console.ReadLine читает строку целиком вместе с пробелами (без перевода строки),
// Array.Reverse переставляет её символы от последнего к первому.
// Время O(n), память O(n), n — длина строки.
using System;

class Program {
    static void Main() {
        char[] s = Console.ReadLine().ToCharArray();
        Array.Reverse(s);
        Console.WriteLine(new string(s));
    }
}
