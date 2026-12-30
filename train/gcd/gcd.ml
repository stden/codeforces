(* Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
   За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
   для чисел до 10^18 — не больше сотни. int в 64-битной OCaml — 63 бита (до 4.6 * 10^18), 10^18 помещается. *)
let rec euclid a b = if b > 0 then euclid b (a mod b) else a

let () = Scanf.scanf " %d %d" (fun a b -> Printf.printf "%d\n" (euclid a b))
