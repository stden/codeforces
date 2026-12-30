// Если A*X + B*Y = 1, то и (X + B, Y - A) — решение, поэтому X достаточно искать
// среди 0, 1, ..., B - 1. Тогда Y = (1 - A*X) / B и |Y| <= A <= 100, так что
// ограничение |X|, |Y| <= 10 000 выполнено. Такое X есть ровно тогда, когда
// НОД(A, B) = 1, иначе остаётся ответ «0 0». Сложность O(B).
// При X >= 1 число 1 - A*X < 0, и остаток от деления на B бывает отрицательным.
// Это не мешает: остаток сравниваем только с нулём, а делим лишь нацело.
open System

[<EntryPoint>]
let main _ =
    let s = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    let a, b = int s.[0], int s.[1]
    match List.tryFind (fun i -> (1 - a * i) % b = 0) [ 0 .. b - 1 ] with
    | Some x -> printfn "%d %d" x ((1 - a * x) / b)
    | None -> printfn "0 0"
    0
