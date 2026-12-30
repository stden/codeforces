// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
program cube;

{$APPTYPE CONSOLE}

var
  c, f: array[0..1023] of Integer;
  n, m, v, j, best: Integer;

begin
  Read(n);
  m := 1 shl n;
  for v := 0 to m - 1 do
    Read(c[v]);
  f[0] := c[0];
  for v := 1 to m - 1 do
  begin
    best := 0;
    for j := 0 to n - 1 do
      if ((v and (1 shl j)) <> 0) and (f[v xor (1 shl j)] > best) then
        best := f[v xor (1 shl j)];
    f[v] := c[v] + best;
  end;
  Writeln(f[m - 1]);
end.
