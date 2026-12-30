(* Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
   разложение получается ровно один раз. Очередное слагаемое пробуем от большего
   к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
   Время O(p(N) * N), где p(30) = 5604 разложения; глубина рекурсии не больше N.
   Printf.printf пишет через буфер канала stdout, поэтому вывод быстрый. *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  (* s — сколько осталось набрать, m — наибольшее разрешённое слагаемое. *)
  let rec gen s m parts =
    if s = 0 then
      Printf.printf "%d = %s\n" n (String.concat " + " (List.map string_of_int parts))
    else
      for x = min s m downto 1 do
        gen (s - x) x (parts @ [ x ])
      done
  in
  gen n n []
