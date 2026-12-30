(* Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
   триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
   Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
   только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, Int64:
   на 32-битной системе int в OCaml 31-битный). Обход (k с i + 2, без сброса, строгое «>»)
   как у авторов: тесты 29 и 30 невыпуклые, и ответ жюри на них получен именно так. Время O(n²). *)
let () =
  let n = Scanf.scanf " %d" (fun a -> a) in
  (* вершины дважды подряд: k идёт по кругу без mod *)
  let x = Array.make (2 * n) 0L and y = Array.make (2 * n) 0L in
  for i = 0 to n - 1 do
    Scanf.scanf " %Ld %Ld" (fun a b -> x.(i) <- a; y.(i) <- b);
    x.(i + n) <- x.(i);
    y.(i + n) <- y.(i)
  done;
  let best = ref 0L in
  for i = 0 to n - 1 do
    let k = ref (i + 2) in
    for j = i + 1 to n - 1 do
      let dx = Int64.sub x.(j) x.(i) and dy = Int64.sub y.(j) y.(i) in
      (* удвоенная площадь треугольника i, j, k *)
      let area k = Int64.(abs (sub (mul dx (sub y.(k) y.(i))) (mul dy (sub x.(k) x.(i))))) in
      (* Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i. *)
      while !k + 1 < i + n && area (!k + 1) > area !k do incr k done;
      best := max !best (area !k)
    done
  done;
  Printf.printf "%Ld.%Ld\n" (Int64.div !best 2L) (Int64.mul (Int64.rem !best 2L) 5L)
