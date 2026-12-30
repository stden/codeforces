(* Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t mod a.(k) = b.(k).
   Перебираем только моменты касания первой шестерёнки: b.(0), b.(0) + a.(0), b.(0) + 2 a.(0), ...
   Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
   НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает int.
   Шагов не больше НОК(a) / a.(0) <= 115 150. Время O(N * НОК(a) / a.(0)), память O(N). *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  let a = Array.init n (fun _ -> Scanf.scanf " %d" (fun x -> x)) in
  let b = Array.init n (fun _ -> Scanf.scanf " %d" (fun x -> x)) in
  let rec find t = if Array.for_all2 (fun x y -> t mod x = y) a b then t else find (t + a.(0)) in
  Printf.printf "%d\n" (find b.(0))
