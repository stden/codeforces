// Решето Эратосфена: s.[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
open System

[<EntryPoint>]
let main _ =
    let n = int (Console.ReadLine())
    let s = Array.create (n + 1) true
    s.[0] <- false
    s.[1] <- false
    let mutable i = 2
    while i * i <= n do
        if s.[i] then
            for j in i * i .. i .. n do
                s.[j] <- false
        i <- i + 1
    let ans = [| for k in 2 .. n do if s.[k] then yield string k |]
    printfn "%s" (String.Join(" ", ans))
    0
