open System

// Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; n < 2 — это одна цифра.
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в int64, поэтому uint64.
// Время O(T * log N).
let rec bin (n: uint64) =
    if n < 2UL then string n else bin (n / 2UL) + string (n % 2UL)

[<EntryPoint>]
let main _ =
    let nums = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    let t = int nums.[0]
    let ans = [ for i in 1 .. t -> bin (uint64 nums.[i]) ]
    printfn "%s" (String.Join("\n", ans))
    0
