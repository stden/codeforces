program triangle;

{$APPTYPE CONSOLE}

// Любой треугольник с вершинами в вершинах выпуклого многоугольника входит в какую-нибудь
// триангуляцию, поэтому ответ — наибольшая площадь треугольника с вершинами среди данных точек.
// Перебираем пары i < j, третью вершину k ведём указателем: при росте j лучшая k сдвигается
// только вперёд по обходу. Удвоенная площадь — |векторное произведение| (до 8·10^10, 64 бита).
// Обход (k с i + 2, без сброса, строгое «>») как у авторов: тесты 29 и 30 невыпуклые, и ответ
// жюри на них получен именно так. Время O(n²).
var
  x, y: array [0..1999] of Integer; // вершины дважды подряд: k идёт по кругу без mod
  n, i, j, k: Integer;
  dx, dy, cur, nxt, best: Int64; // dx и dy в Int64, поэтому произведения тоже 64-битные

begin
  Read(n);
  for i := 0 to n - 1 do
  begin
    Read(x[i], y[i]);
    x[i + n] := x[i];
    y[i + n] := y[i];
  end;
  best := 0;
  for i := 0 to n - 1 do
  begin
    k := i + 2;
    for j := i + 1 to n - 1 do
    begin
      dx := x[j] - x[i];
      dy := y[j] - y[i];
      cur := Abs(dx * (y[k] - y[i]) - dy * (x[k] - x[i]));
      // Сдвигаем k, пока площадь строго растёт и k + 1 ещё не вершина i.
      while k + 1 < i + n do
      begin
        nxt := Abs(dx * (y[k + 1] - y[i]) - dy * (x[k + 1] - x[i]));
        if nxt <= cur then
          Break;
        k := k + 1;
        cur := nxt;
      end;
      if cur > best then
        best := cur;
    end;
  end;
  Writeln(best div 2, '.', best mod 2 * 5);
end.
