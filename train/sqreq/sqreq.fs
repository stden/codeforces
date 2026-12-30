open System

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (int64), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1). float и printf в F# всегда с InvariantCulture (точка, не запятая).
[<EntryPoint>]
let main _ =
    let v =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map (fun s -> int64 (round (float s * 1000.0)))
    let a, b, c = v.[0], v.[1], v.[2]
    let d = b * b - 4L * a * c
    if a = 0L && b = 0L then printfn "%d" (if c = 0L then -1 else 0)
    elif a = 0L then printfn "1 %.10f" (float (-c) / float b)
    elif d < 0L then printfn "0"
    elif d = 0L then printfn "1 %.10f" (float (-b) / float (2L * a))
    else
        let x1 = (float (-b) - sqrt (float d)) / float (2L * a)
        let x2 = (float (-b) + sqrt (float d)) / float (2L * a)
        printfn "2 %.10f %.10f" (min x1 x2) (max x1 x2)
    0
