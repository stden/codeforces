let () =
  let x, n = Scanf.scanf " %s %d" (fun a b -> (a, b)) in
  (* Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
     и для каждой группы пишем её длину, затем саму цифру.
     Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
     Сложность O(суммарной длины всех членов). *)
  let s = ref x in
  print_endline !s;
  for _ = 2 to n do
    let t = Buffer.create 16 in
    let len = String.length !s in
    let i = ref 0 in
    while !i < len do
      let j = ref !i in
      while !j < len && !s.[!j] = !s.[!i] do
        incr j
      done;
      (* группа s[i..j-1]: длина и цифра *)
      Buffer.add_string t (string_of_int (!j - !i));
      Buffer.add_char t !s.[!i];
      i := !j
    done;
    s := Buffer.contents t;
    print_endline !s
  done
