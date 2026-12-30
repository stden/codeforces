(* Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
   в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
   произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
   на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
   если встретились повороты в обе стороны. Время O(n), память O(n). *)
let () =
  let ib = Scanf.Scanning.open_in "polygon.in" in
  let n = Scanf.bscanf ib " %d" (fun a -> a) in
  let x = Array.make n 0 and y = Array.make n 0 in
  for i = 0 to n - 1 do
    Scanf.bscanf ib " %d %d" (fun a b -> x.(i) <- a; y.(i) <- b)
  done;
  Scanf.Scanning.close_in ib;
  let left = ref false and right = ref false in
  for i = 0 to n - 1 do
    let j = (i + 1) mod n and k = (i + 2) mod n in
    (* Векторное произведение рёбер i->j и j->k: поворот в вершине j. *)
    let cr = (x.(j) - x.(i)) * (y.(k) - y.(j)) - (y.(j) - y.(i)) * (x.(k) - x.(j)) in
    if cr > 0 then left := true;
    if cr < 0 then right := true
  done;
  let oc = open_out "polygon.out" in
  output_string oc (if !left && !right then "NO\n" else "YES\n");
  close_out oc
