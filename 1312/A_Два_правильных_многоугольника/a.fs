open System

[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let t = nums.[0]
    let ans =
        [ for i in 0 .. t - 1 do
            let n = nums.[1 + 2 * i]
            let m = nums.[2 + 2 * i]
            // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
            yield (if n % m = 0 then "YES" else "NO") ]
    printfn "%s" (String.Join("\n", ans))
    0
