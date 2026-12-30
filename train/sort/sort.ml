(* Числа не больше 1000, поэтому сортируем подсчётом: cnt.(v) — сколько раз
   встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt.(v) раз.
   Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
   Ввод до 1.5 МБ, а Scanf медленный: читаем файл целиком и делим на числа. *)
let () =
  let ic = open_in "sort.in" in
  let text = String.map (fun c -> if c = '\n' || c = '\r' || c = '\t' then ' ' else c) (In_channel.input_all ic) in
  close_in ic;
  let nums = Array.of_list (List.filter_map int_of_string_opt (String.split_on_char ' ' text)) in
  let n = nums.(0) in
  let cnt = Array.make 1001 0 in
  for i = 1 to n do
    cnt.(nums.(i)) <- cnt.(nums.(i)) + 1
  done;
  (* Список собираем с конца: от 1000 к 1, добавляя числа в начало. *)
  let ans = ref [] in
  for v = 1000 downto 1 do
    for _ = 1 to cnt.(v) do
      ans := string_of_int v :: !ans
    done
  done;
  let oc = open_out "sort.out" in
  output_string oc (String.concat " " !ans ^ "\n");
  close_out oc
