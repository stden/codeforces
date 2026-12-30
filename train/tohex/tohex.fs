open System

// sprintf "%X" n даёт запись n в шестнадцатеричной системе заглавными буквами A-F
// без ведущих нулей, для 0 — "0". Без встроенной функции: делим n на 16,
// остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
[<EntryPoint>]
let main _ =
    let ans =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map (fun s -> sprintf "%X" (int64 s))
    printfn "%s" (String.Join("\n", ans))
    0
