// Числа не больше 1000, поэтому сортируем подсчётом: cnt.[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt.[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
open System
open System.IO

[<EntryPoint>]
let main _ =
    let nums =
        File.ReadAllText("sort.in").Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n = nums.[0]
    let cnt = Array.create 1001 0
    for i in 1 .. n do
        cnt.[nums.[i]] <- cnt.[nums.[i]] + 1
    let ans =
        [| for v in 1 .. 1000 do
            for _ in 1 .. cnt.[v] do
                yield string v |]
    File.WriteAllText("sort.out", String.Join(" ", ans) + "\n")
    0
