(* Идея: кладём числа последовательности в хеш-таблицу Hashtbl. Проверка «есть ли x»
   занимает в среднем O(1), а просмотр всей последовательности — O(n):
   n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
   Ввод большой (до 3 МБ), а Scanf медленный: читаем весь ввод разом и делим на числа. *)
let () =
  let text = In_channel.input_all stdin in
  let text = String.map (fun c -> if c = '\n' || c = '\r' || c = '\t' then ' ' else c) text in
  let nums = Array.of_list (List.filter_map int_of_string_opt (String.split_on_char ' ' text)) in
  let n = nums.(0) in
  let s = Hashtbl.create n in
  for i = 2 to n + 1 do
    Hashtbl.replace s nums.(i) ()
  done;
  for i = n + 2 to Array.length nums - 1 do
    print_string (if Hashtbl.mem s nums.(i) then "YES\n" else "NO\n")
  done
