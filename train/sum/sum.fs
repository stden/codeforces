// Идея: числа и их сумма доходят до 2^63 - 1. В int (до 2^31 - 1) они не помещаются,
// а 64-битный знаковый int64 вмещает ровно до 2^63 - 1, поэтому складываем в нём
// без переполнения. Время O(1), память O(1).
open System

[<EntryPoint>]
let main _ =
    let nums = Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
    printfn "%d" (int64 nums.[0] + int64 nums.[1])
    0
