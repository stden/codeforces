(* Идея: read_line читает строку целиком вместе с пробелами (без перевода строки),
   i-й символ ответа — (n - 1 - i)-й символ строки.
   Время O(n), память O(n), n — длина строки. *)
let () =
  let s = read_line () in
  let n = String.length s in
  print_endline (String.init n (fun i -> s.[n - 1 - i]))
