(* Запишем w в уравновешенной троичной системе (цифры -1, 0, 1). От лёгкой гирьки
   к тяжёлым смотрим на остаток w от деления на 3: 1 — гирька на правую чашу, предмету
   остаётся w - 1; 2 — гирька на левую чашу к предмету, там уже w + 1; 0 — гирька не нужна.
   Теперь w делится на 3: делим и берём следующую гирьку, она в 3 раза тяжелее.
   Время O(log w), не больше 20 шагов. Вес w храним в Int64: он бывает больше 2^30,
   а int в 32-битном OCaml 31-битный. *)
let () =
  let w = ref (Scanf.scanf " %Ld" (fun x -> x)) in
  let left = ref "" and right = ref "" in
  let k = ref 1 in
  while !w > 0L do
    let r = Int64.rem !w 3L in
    if r = 1L then begin
      right := !right ^ string_of_int !k ^ " ";
      w := Int64.pred !w
    end else if r = 2L then begin
      left := !left ^ string_of_int !k ^ " ";
      w := Int64.succ !w
    end;
    w := Int64.div !w 3L;
    incr k
  done;
  print_endline !left;
  print_endline !right
