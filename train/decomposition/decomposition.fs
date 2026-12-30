open System
open System.Text

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время и память O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
[<EntryPoint>]
let main _ =
    let n = int (Console.In.ReadToEnd().Trim())
    let ans = StringBuilder()
    // s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
    let rec gen s m parts =
        if s = 0 then
            ans.Append(n).Append(" = ").Append(String.concat " + " (List.map string parts)).Append('\n') |> ignore
        else
            for x in min s m .. -1 .. 1 do
                gen (s - x) x (parts @ [ x ])
    gen n n []
    printf "%s" (ans.ToString())
    0
