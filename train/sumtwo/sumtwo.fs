// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы int, поэтому int64.
open System

[<EntryPoint>]
let main _ =
    let s = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    let n = int s.[0]
    let x = int64 s.[1]
    let a = Array.init n (fun k -> int64 s.[2 + k])
    let mutable i = 0
    let mutable j = n - 1
    while i <= j && a.[i] + a.[j] <> x do
        if a.[i] + a.[j] < x then i <- i + 1 else j <- j - 1
    printfn "%s" (if i <= j then "YES" else "NO")
    0
