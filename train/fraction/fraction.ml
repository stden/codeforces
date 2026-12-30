(* Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
   Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
   Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
   Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов. *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  let rec root r = if (r + 1) * (r + 1) <= n then root (r + 1) else r in
  let r = root 0 in
  let rec per m d a =
    if a = 2 * r then []
    else
      let m = d * a - m in
      let d = (n - m * m) / d in
      let a = (r + m) / d in
      a :: per m d a
  in
  if r * r = n then Printf.printf "[%d]\n" r
  else Printf.printf "[%d;(%s)]\n" r (String.concat "," (List.map string_of_int (per 0 1 r)))
