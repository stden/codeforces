open System

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
[<EntryPoint>]
let main _ =
    let n = int (Console.In.ReadToEnd().Trim())
    let mutable r = 0
    while (r + 1) * (r + 1) <= n do
        r <- r + 1
    if r * r = n then
        printfn "[%d]" r
    else
        let per = ResizeArray<int>()
        let mutable m = 0
        let mutable d = 1
        let mutable a = r
        while a <> 2 * r do
            m <- d * a - m
            d <- (n - m * m) / d
            a <- (r + m) / d
            per.Add a
        printfn "[%d;(%s)]" r (String.Join(",", per))
    0
