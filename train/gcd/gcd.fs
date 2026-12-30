open System

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в int, поэтому int64.
let rec euclid a b = if b > 0L then euclid b (a % b) else a

[<EntryPoint>]
let main _ =
    let s = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    printfn "%d" (euclid (int64 s.[0]) (int64 s.[1]))
    0
