open System
open System.Text

[<EntryPoint>]
let main _ =
    let tok = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    let mutable s = tok.[0]
    let n = int tok.[1]
    // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
    // и для каждой группы пишем её длину, затем саму цифру.
    // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
    // Сложность O(суммарной длины всех членов).
    printfn "%s" s
    for _ in 2 .. n do
        let t = StringBuilder()
        let mutable i = 0
        while i < s.Length do
            let mutable j = i
            while j < s.Length && s.[j] = s.[i] do
                j <- j + 1
            t.Append(j - i).Append(s.[i]) |> ignore // группа s[i..j-1]: длина и цифра
            i <- j
        s <- t.ToString()
        printfn "%s" s
    0
