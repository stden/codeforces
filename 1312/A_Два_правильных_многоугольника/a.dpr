program a;

{$APPTYPE CONSOLE}

var
  t, n, m, i: Integer;

begin
  Readln(t);
  for i := 1 to t do
  begin
    Read(n, m);
    // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    if n mod m = 0 then
      Writeln('YES')
    else
      Writeln('NO');
  end;
end.
