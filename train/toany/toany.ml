(* Если n < b, это одна цифра (и n = 0 даёт "0"); иначе пишем n / b в системе b
   и приписываем младшую цифру n mod b (10..35 — буквы A..Z). n до 10^18 — int (63 бита).
   Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк. *)
let dig = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

let rec conv n b =
  if n < b then String.make 1 dig.[n]
  else conv (n / b) b ^ String.make 1 dig.[n mod b]

let () =
  try
    while true do
      let n, b = Scanf.scanf " %d %d" (fun x y -> (x, y)) in
      Printf.printf "%s\n" (conv n b)
    done
  with End_of_file -> ()
