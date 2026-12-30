// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
open System

[<EntryPoint>]
let main _ =
    let s = Console.In.ReadToEnd().Trim()
    let n = s.Length
    // i — номер символа (с нуля), st — стек ожиданий, вершина в голове списка.
    let rec go i st =
        let c = if i < n then string s.[i] else "END"
        let top = List.head st
        if c = "(" then go (i + 1) ("|" :: st)
        elif c <> top then sprintf "at position %d: expected ( or %s, found %s" (i + 1) top c
        elif c = "|" then go (i + 1) (")" :: List.tail st)
        elif c = "END" then sprintf "correct, length = %d" n
        else go (i + 1) (List.tail st)
    printfn "%s" (go 0 [ "END" ])
    0
