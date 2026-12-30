open System
open System.Text

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).
[<EntryPoint>]
let main _ =
    let v =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int64
    let n = int v.[0]
    let x0, y0 = v.[1], v.[2]
    let x = Array.init n (fun i -> v.[1 + 2 * i] - x0) // координаты вершин относительно p0
    let y = Array.init n (fun i -> v.[2 + 2 * i] - y0)
    if x.[1] * y.[2] - y.[1] * x.[2] < 0L then // обход по часовой стрелке: разворачиваем, p0 остаётся первой
        Array.Reverse(x, 1, n - 1)
        Array.Reverse(y, 1, n - 1)
    let k = int v.[2 * n + 1]
    let ans = StringBuilder()
    for t in 0 .. k - 1 do
        let a = v.[2 * n + 2 + 2 * t] - x0 // q относительно p0
        let b = v.[2 * n + 3 + 2 * t] - y0
        let c1 = x.[1] * b - y.[1] * a // > 0: q левее луча p0→p1
        let c2 = x.[n - 1] * b - y.[n - 1] * a // < 0: q правее луча p0→p[n-1]
        if c1 < 0L || c2 > 0L then
            ans.AppendLine("OUTSIDE") |> ignore
        else
            let mutable lo = 1
            let mutable hi = n - 1
            while hi - lo > 1 do
                let mid = (lo + hi) / 2
                if x.[mid] * b - y.[mid] * a >= 0L then lo <- mid else hi <- mid
            let c = (x.[hi] - x.[lo]) * (b - y.[lo]) - (y.[hi] - y.[lo]) * (a - x.[lo])
            let res = if c < 0L then "OUTSIDE" elif c = 0L || c1 = 0L || c2 = 0L then "BORDER" else "INSIDE"
            ans.AppendLine(res) |> ignore
    Console.Write(ans.ToString())
    0
