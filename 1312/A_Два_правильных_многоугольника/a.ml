let () =
  let t = Scanf.scanf " %d" (fun x -> x) in
  for _ = 1 to t do
    let n, m = Scanf.scanf " %d %d" (fun a b -> (a, b)) in
    (* Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m. *)
    print_endline (if n mod m = 0 then "YES" else "NO")
  done
