// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (bigint). Время O(k) умножений.
open System

[<EntryPoint>]
let main _ =
    let a =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n, m = a.[0], a.[1]
    let mutable ans = 1I
    for i in 0 .. min n m - 1 do
        ans <- ans * bigint (n - i)
    printfn "%s" (string ans)
    0
