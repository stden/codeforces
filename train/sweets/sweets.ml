(* Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
   вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
   При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
   и k раз умножаем его на короткое число с переносом. Время O(k * число цифр). *)
let () =
  let n, m = Scanf.scanf " %d %d" (fun a b -> (a, b)) in
  let d = Array.make 200 0 in (* цифры ответа, младшая первая *)
  let len = ref 1 in
  d.(0) <- 1;
  for i = 0 to min n m - 1 do
    let c = ref 0 in (* перенос *)
    for j = 0 to !len - 1 do
      c := !c + d.(j) * (n - i);
      d.(j) <- !c mod 10;
      c := !c / 10
    done;
    while !c > 0 do
      d.(!len) <- !c mod 10;
      incr len;
      c := !c / 10
    done
  done;
  for j = !len - 1 downto 0 do
    print_int d.(j)
  done;
  print_newline ()
