(* Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
   Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
   Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
   между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
   снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
   или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
   Всё в целых числах: координаты до 10^7 помещаются в int, а произведения до 8·10^14
   считаем в Int64 (на 32-битной системе int мал). Время O(N + K log N).
   Ввод читаем целиком: Scanf на 4·10^5 чисел слишком медленный. *)
let () =
  let s = String.map (fun c -> if c <= ' ' then ' ' else c) (In_channel.input_all stdin) in
  let v = Array.map int_of_string (Array.of_list (List.filter (fun w -> w <> "") (String.split_on_char ' ' s))) in
  (* векторное произведение [(ax, ay), (bx, by)] *)
  let cross ax ay bx by = Int64.(sub (mul (of_int ax) (of_int by)) (mul (of_int ay) (of_int bx))) in
  let n = v.(0) in
  let x0 = v.(1) and y0 = v.(2) in
  let x = Array.init n (fun i -> v.(1 + 2 * i) - x0) in (* координаты вершин относительно p0 *)
  let y = Array.init n (fun i -> v.(2 + 2 * i) - y0) in
  if cross x.(1) y.(1) x.(2) y.(2) < 0L then (* обход по часовой стрелке: разворачиваем, p0 остаётся первой *)
    for i = 1 to (n - 1) / 2 do
      let tmp = x.(i) in x.(i) <- x.(n - i); x.(n - i) <- tmp;
      let tmp = y.(i) in y.(i) <- y.(n - i); y.(n - i) <- tmp
    done;
  let k = v.(2 * n + 1) in
  let ans = Buffer.create (8 * k + 1) in
  for t = 0 to k - 1 do
    let a = v.(2 * n + 2 + 2 * t) - x0 in (* q относительно p0 *)
    let b = v.(2 * n + 3 + 2 * t) - y0 in
    let c1 = cross x.(1) y.(1) a b in (* > 0: q левее луча p0→p1 *)
    let c2 = cross x.(n - 1) y.(n - 1) a b in (* < 0: q правее луча p0→p[n-1] *)
    let res =
      if c1 < 0L || c2 > 0L then "OUTSIDE"
      else begin
        let lo = ref 1 and hi = ref (n - 1) in
        while !hi - !lo > 1 do
          let mid = (!lo + !hi) / 2 in
          if cross x.(mid) y.(mid) a b >= 0L then lo := mid else hi := mid
        done;
        let c = cross (x.(!hi) - x.(!lo)) (y.(!hi) - y.(!lo)) (a - x.(!lo)) (b - y.(!lo)) in
        if c < 0L then "OUTSIDE"
        else if c = 0L || c1 = 0L || c2 = 0L then "BORDER"
        else "INSIDE"
      end
    in
    Buffer.add_string ans res;
    Buffer.add_char ans '\n'
  done;
  print_string (Buffer.contents ans)
