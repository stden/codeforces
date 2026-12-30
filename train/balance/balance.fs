// Запишем w в уравновешенной троичной системе (цифры -1, 0, 1). От лёгкой гирьки
// к тяжёлым смотрим на остаток w от деления на 3: 1 — гирька на правую чашу, предмету
// остаётся w - 1; 2 — гирька на левую чашу к предмету, там уже w + 1; 0 — гирька не нужна.
// Теперь w делится на 3: делим и берём следующую гирьку, она в 3 раза тяжелее.
// Время O(log w), не больше 20 шагов; хватит 32-битного целого: w + 1 < 2^31.
open System

[<EntryPoint>]
let main _ =
    let mutable w = int (Console.In.ReadToEnd().Trim())
    let mutable left = ""
    let mutable right = ""
    let mutable k = 1
    while w > 0 do
        if w % 3 = 1 then
            right <- right + string k + " "
            w <- w - 1
        elif w % 3 = 2 then
            left <- left + string k + " "
            w <- w + 1
        w <- w / 3
        k <- k + 1
    printfn "%s" left
    printfn "%s" right
    0
