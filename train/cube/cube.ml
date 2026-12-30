(* Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
   Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
   f.(v) — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
   Сложность O(2^N * N), память O(2^N). *)
let () =
  let n = Scanf.scanf " %d" (fun x -> x) in
  let m = 1 lsl n in
  let c = Array.init m (fun _ -> Scanf.scanf " %d" (fun x -> x)) in
  let f = Array.make m 0 in
  f.(0) <- c.(0);
  for v = 1 to m - 1 do
    let best = ref 0 in
    for j = 0 to n - 1 do
      if v land (1 lsl j) <> 0 then best := max !best f.(v lxor (1 lsl j))
    done;
    f.(v) <- c.(v) + !best
  done;
  print_int f.(m - 1);
  print_newline ()
