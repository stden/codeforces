program inside;

{$APPTYPE CONSOLE}

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).

const
  MaxN = 100000;

var
  x, y: array[0..MaxN - 1] of Int64;
  n, k, i, t, lo, hi, mid: Integer;
  x0, y0, a, b, c1, c2, c, s: Int64;

begin
  Read(n);
  for i := 0 to n - 1 do
    Read(x[i], y[i]);
  x0 := x[0];
  y0 := y[0];
  for i := 0 to n - 1 do // координаты вершин относительно p0
  begin
    x[i] := x[i] - x0;
    y[i] := y[i] - y0;
  end;
  if x[1] * y[2] - y[1] * x[2] < 0 then // обход по часовой стрелке: разворачиваем, p0 остаётся первой
    for i := 1 to (n - 1) div 2 do
    begin
      s := x[i]; x[i] := x[n - i]; x[n - i] := s;
      s := y[i]; y[i] := y[n - i]; y[n - i] := s;
    end;
  Read(k);
  for t := 1 to k do
  begin
    Read(a, b);
    a := a - x0; // q относительно p0
    b := b - y0;
    c1 := x[1] * b - y[1] * a; // > 0: q левее луча p0→p1
    c2 := x[n - 1] * b - y[n - 1] * a; // < 0: q правее луча p0→p[n-1]
    if (c1 < 0) or (c2 > 0) then
    begin
      Writeln('OUTSIDE');
      Continue;
    end;
    lo := 1;
    hi := n - 1;
    while hi - lo > 1 do
    begin
      mid := (lo + hi) div 2;
      if x[mid] * b - y[mid] * a >= 0 then
        lo := mid
      else
        hi := mid;
    end;
    c := (x[hi] - x[lo]) * (b - y[lo]) - (y[hi] - y[lo]) * (a - x[lo]);
    if c < 0 then
      Writeln('OUTSIDE')
    else if (c = 0) or (c1 = 0) or (c2 = 0) then
      Writeln('BORDER')
    else
      Writeln('INSIDE');
  end;
end.
