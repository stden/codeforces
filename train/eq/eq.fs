open System
open System.Globalization

// Идея: числа вроде 0.1 хранятся в двоичной записи неточно, поэтому a + b == c может
// не выполниться для верного равенства (0.1 + 0.2 != 0.3). Сравниваем |a + b - c| с eps.
// Знаков после точки не больше 7: если a + b != c, то |a + b - c| >= 10^-7, а погрешность
// double для чисел до 1000 — около 10^-12. Поэтому eps = 10^-8 надёжно разделяет случаи.
// Время O(1), память O(1).
[<EntryPoint>]
let main _ =
    // InvariantCulture: в дробях точка, а в русской локали Parse ждёт запятую.
    let x =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map (fun s -> Double.Parse(s, CultureInfo.InvariantCulture))
    printfn "%s" (if abs (x.[0] + x.[1] - x.[2]) < 1e-8 then "YES" else "NO")
    0
