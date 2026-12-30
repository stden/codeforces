// Идея: кладём числа последовательности в хеш-множество HashSet. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
open System
open System.Collections.Generic

[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n = nums.[0]
    let s = HashSet<int>(nums.[2 .. n + 1])
    let ans = nums.[n + 2 ..] |> Array.map (fun x -> if s.Contains x then "YES" else "NO")
    printfn "%s" (String.Join("\n", ans))
    0
