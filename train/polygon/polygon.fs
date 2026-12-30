// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
open System
open System.IO

[<EntryPoint>]
let main _ =
    let nums =
        File.ReadAllText("polygon.in").Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int64
    let n = int nums.[0]
    let x = Array.init n (fun i -> nums.[1 + 2 * i])
    let y = Array.init n (fun i -> nums.[2 + 2 * i])
    // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
    let cr =
        Array.init n (fun i ->
            let j, k = (i + 1) % n, (i + 2) % n
            (x.[j] - x.[i]) * (y.[k] - y.[j]) - (y.[j] - y.[i]) * (x.[k] - x.[j]))
    let left = Array.exists (fun c -> c > 0L) cr
    let right = Array.exists (fun c -> c < 0L) cr
    File.WriteAllText("polygon.out", (if left && right then "NO" else "YES") + "\n")
    0
