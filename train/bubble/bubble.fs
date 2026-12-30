// Сортируем встроенной сортировкой Array.sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но Array.sort короче и быстрее.
// Числа до 10^9 помещаются в 32-битный int.
open System

[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n = nums.[0]
    let a = Array.sort nums.[1 .. n]
    printfn "%s" (String.Join(" ", a))
    0
