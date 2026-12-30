(* Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
   Если a.(i) + a.(j) < x, то a.(i) мало даже с самым большим из оставшихся — сдвигаем i.
   Если a.(i) + a.(j) > x, то a.(j) велико даже с самым маленьким — сдвигаем j.
   Индексы могут совпадать (x = a.(i) + a.(i)), поэтому цикл идёт, пока i <= j.
   Время O(n), память O(n). x и сумма доходят до 2·10^9, поэтому числа в Int64:
   в 32-битном OCaml int только 31 бит. *)
let () =
  let n, x = Scanf.scanf " %d %Ld" (fun a b -> (a, b)) in
  let a = Array.init n (fun _ -> Scanf.scanf " %Ld" (fun v -> v)) in
  let i = ref 0 and j = ref (n - 1) in
  while !i <= !j && Int64.add a.(!i) a.(!j) <> x do
    if Int64.add a.(!i) a.(!j) < x then incr i else decr j
  done;
  print_endline (if !i <= !j then "YES" else "NO")
