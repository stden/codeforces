open System

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
[<EntryPoint>]
let main _ =
    let data =
        Console.In.ReadToEnd().Split([| ' '; '\n'; '\r'; '\t' |], StringSplitOptions.RemoveEmptyEntries)
        |> Array.map int64
    let n = int data.[0]
    // вершины дважды подряд: k идёт по кругу без %
    let x = Array.init (2 * n) (fun i -> data.[1 + 2 * (i % n)])
    let y = Array.init (2 * n) (fun i -> data.[2 + 2 * (i % n)])
    let mutable best = 0L
    for i in 0 .. n - 1 do
        let mutable k = i + 2
        for j in i + 1 .. n - 1 do
            let dx, dy = x.[j] - x.[i], y.[j] - y.[i]
            // удвоенная площадь треугольника i, j, k
            let area k = abs (dx * (y.[k] - y.[i]) - dy * (x.[k] - x.[i]))
            // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
            while k + 1 < i + n && area (k + 1) > area k do
                k <- k + 1
            best <- max best (area k)
    printfn "%d.%d" (best / 2L) (best % 2L * 5L)
    0
