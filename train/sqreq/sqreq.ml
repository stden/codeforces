(* Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
   (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
   они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
   до 5*10^14 (Int64: в 32-битном OCaml int только 31 бит), и случаи D < 0, D = 0,
   D > 0 различаются без погрешности.
   Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
   иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
   Время O(1), память O(1). *)
let () =
  Scanf.scanf " %f %f %f" (fun x y z ->
    let r v = Int64.of_float (Float.round (v *. 1000.)) in
    let a = r x and b = r y and c = r z in
    let d = Int64.(sub (mul b b) (mul 4L (mul a c))) in
    let f = Int64.to_float in (* Int64 -> float *)
    if a = 0L && b = 0L then print_endline (if c = 0L then "-1" else "0")
    else if a = 0L then Printf.printf "1 %.10f\n" (-. f c /. f b)
    else if d < 0L then print_endline "0"
    else if d = 0L then Printf.printf "1 %.10f\n" (-. f b /. (2. *. f a))
    else
      let x1 = (-. f b -. sqrt (f d)) /. (2. *. f a) in
      let x2 = (-. f b +. sqrt (f d)) /. (2. *. f a) in
      Printf.printf "2 %.10f %.10f\n" (min x1 x2) (max x1 x2))
