// Идея: Console.ReadLine читает строку целиком вместе с пробелами (без перевода строки),
// Array.rev ставит её символы от последнего к первому.
// Время O(n), память O(n), n — длина строки.
open System

[<EntryPoint>]
let main _ =
    let s = Console.ReadLine()
    printfn "%s" (String(Array.rev (s.ToCharArray())))
    0
