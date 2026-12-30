// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
program polygon;

{$APPTYPE CONSOLE}

var
  x, y: array[0..99999] of Int64;
  n, i, j, k: Integer;
  cr: Int64;
  left, right: Boolean;

begin
  Assign(Input, 'polygon.in');
  Reset(Input);
  Assign(Output, 'polygon.out');
  Rewrite(Output);
  Read(n);
  for i := 0 to n - 1 do
    Read(x[i], y[i]);
  left := False;
  right := False;
  for i := 0 to n - 1 do
  begin
    j := (i + 1) mod n;
    k := (i + 2) mod n;
    // Векторное произведение рёбер i->j и j->k: поворот в вершине j.
    cr := (x[j] - x[i]) * (y[k] - y[j]) - (y[j] - y[i]) * (x[k] - x[j]);
    if cr > 0 then
      left := True;
    if cr < 0 then
      right := True;
  end;
  if left and right then
    Writeln('NO')
  else
    Writeln('YES');
  Close(Input);
  Close(Output);
end.
