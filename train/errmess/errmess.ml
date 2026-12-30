(* Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
   то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
   допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
   другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
   на позиции n + 1. Время O(n), память O(n). *)
let () =
  let s = String.trim (read_line ()) in
  let n = String.length s in
  (* i — номер символа (с нуля), st — стек ожиданий, вершина в голове списка. *)
  let rec go i st =
    let c = if i < n then String.make 1 s.[i] else "END" in
    let top = List.hd st in
    if c = "(" then go (i + 1) ("|" :: st)
    else if c <> top then Printf.printf "at position %d: expected ( or %s, found %s\n" (i + 1) top c
    else if c = "|" then go (i + 1) (")" :: List.tl st)
    else if c = "END" then Printf.printf "correct, length = %d\n" n
    else go (i + 1) (List.tl st)
  in
  go 0 [ "END" ]
