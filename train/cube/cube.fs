// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f.[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
open System

[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n = nums.[0]
    let m = 1 <<< n
    let c = nums.[1 .. m]
    let f = Array.create m 0
    f.[0] <- c.[0]
    for v in 1 .. m - 1 do
        f.[v] <- c.[v] + List.max [ for j in 0 .. n - 1 do if (v &&& (1 <<< j)) <> 0 then yield f.[v ^^^ (1 <<< j)] ]
    printfn "%d" f.[m - 1]
    0
