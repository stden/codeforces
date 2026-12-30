(* Решето Эратосфена: символ k в s равен '1', пока число k не вычеркнуто как составное;
   0 и 1 не простые. Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
   меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
   Флаги хранятся в Bytes (10^7 байт): bool array тратит 8 байт на элемент.
   Время O(N log log N), память O(N). *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  let s = Bytes.make (n + 1) '1' in
  Bytes.set s 0 '0';
  Bytes.set s 1 '0';
  let i = ref 2 in
  while !i * !i <= n do
    if Bytes.get s !i = '1' then begin
      let j = ref (!i * !i) in
      while !j <= n do
        Bytes.set s !j '0';
        j := !j + !i
      done
    end;
    incr i
  done;
  for k = 2 to n do
    if Bytes.get s k = '1' then begin
      if k > 2 then print_char ' ';
      print_int k
    end
  done;
  print_newline ()
