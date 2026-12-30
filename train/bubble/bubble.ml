(* Сортируем встроенной сортировкой Array.sort: O(n log n). Пузырёк из условия делает до
   n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но Array.sort короче и быстрее. *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  let a = Array.init n (fun _ -> Scanf.scanf " %d" (fun x -> x)) in
  Array.sort compare a;
  print_endline (String.concat " " (Array.to_list (Array.map string_of_int a)))
