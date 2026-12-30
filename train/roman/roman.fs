// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
open System
open System.Text

[<EntryPoint>]
let main _ =
    let table =
        [ (1000, "M"); (900, "CM"); (500, "D"); (400, "CD"); (100, "C"); (90, "XC")
          (50, "L"); (40, "XL"); (10, "X"); (9, "IX"); (5, "V"); (4, "IV"); (1, "I") ]
    let nums =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int
    let ans = StringBuilder()
    for k in 1 .. nums.[0] do
        let mutable n = nums.[k]
        for (v, r) in table do
            while n >= v do
                ans.Append(r) |> ignore
                n <- n - v
        ans.Append('\n') |> ignore
    Console.Write(ans)
    0
