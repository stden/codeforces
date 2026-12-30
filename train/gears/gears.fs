open System

// Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a[k] = b[k].
// Перебираем только моменты касания первой шестерёнки: b[0], b[0] + a[0], b[0] + 2 a[0], ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного int.
// Шагов не больше НОК(a) / a[0] <= 115 150. Время O(N * НОК(a) / a[0]), память O(N).
[<EntryPoint>]
let main _ =
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let n = nums.[0]
    let a, b = nums.[1 .. n], nums.[n + 1 .. 2 * n]
    let t =
        Seq.initInfinite (fun i -> b.[0] + i * a.[0])
        |> Seq.find (fun t -> Array.forall2 (fun x y -> t % x = y) a b)
    printfn "%d" t
    0
