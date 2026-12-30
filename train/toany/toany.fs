// Если n < b, это одна цифра (и n = 0 даёт "0"); иначе пишем n / b в системе b
// и приписываем младшую цифру n % b (10..35 — буквы A..Z). n до 10^18 — int64.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
open System

let dig = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

let rec conv (n: int64) (b: int64) =
    if n < b then string dig.[int n]
    else conv (n / b) b + string dig.[int (n % b)]

[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int64
    let ans = [ for p in Array.chunkBySize 2 nums -> conv p.[0] p.[1] ]
    printfn "%s" (String.Join("\n", ans))
    0
