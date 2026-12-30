(* Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
   то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
   Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
   Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
   d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^30 и помещается даже
   в 31-битный int OCaml на 32-битной системе. *)
let () =
  let ib = Scanf.Scanning.open_in "prime2.in" in
  let p = Scanf.bscanf ib " %d" (fun a -> a) in
  Scanf.Scanning.close_in ib;
  let d = ref 2 in
  while !d * !d <= p && p mod !d <> 0 do
    incr d
  done;
  let oc = open_out "prime2.out" in
  output_string oc (if p > 1 && !d * !d > p then "YES\n" else "NO\n");
  close_out oc
