(* Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; n < 2 — это одна цифра.
   В тестах есть n = 2^63 (больше 10^18 из условия), а int в OCaml 63-битный, поэтому Int64
   без знака: "0u" при чтении, unsigned_div и unsigned_rem при делении. Время O(T * log N). *)
let rec bin n =
  if Int64.unsigned_compare n 2L < 0 then Int64.to_string n
  else bin (Int64.unsigned_div n 2L) ^ Int64.to_string (Int64.unsigned_rem n 2L)

let () =
  let t = Scanf.scanf " %d" (fun x -> x) in
  for _ = 1 to t do
    print_endline (Scanf.scanf " %s" (fun s -> bin (Int64.of_string ("0u" ^ s))))
  done
