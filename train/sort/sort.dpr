// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
program sort;

{$APPTYPE CONSOLE}

var
  cnt: array[1..1000] of Integer;
  n, i, v, k: Integer;

begin
  Assign(Input, 'sort.in');
  Reset(Input);
  Assign(Output, 'sort.out');
  Rewrite(Output);
  Read(n);
  for i := 1 to n do
  begin
    Read(v);
    Inc(cnt[v]);
  end;
  for v := 1 to 1000 do
    for k := 1 to cnt[v] do
    begin
      Dec(n); // осталось вывести n чисел; после последнего — перевод строки
      if n > 0 then
        Write(v, ' ')
      else
        Writeln(v);
    end;
  Close(Input);
  Close(Output);
end.
