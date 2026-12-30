program sqreq;

{$APPTYPE CONSOLE}

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (Int64), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).

var
  x, y, z, x1, x2: Double;
  a, b, c, d: Int64;

begin
  Read(x, y, z);
  a := Round(x * 1000);
  b := Round(y * 1000);
  c := Round(z * 1000);
  d := b * b - 4 * a * c;
  if (a = 0) and (b = 0) then
  begin
    if c = 0 then
      Writeln(-1)
    else
      Writeln(0);
  end
  else if a = 0 then
    Writeln('1 ', -c / b:0:10)
  else if d < 0 then
    Writeln(0)
  else if d = 0 then
    Writeln('1 ', -b / (2 * a):0:10)
  else
  begin
    x1 := (-b - Sqrt(d)) / (2 * a);
    x2 := (-b + Sqrt(d)) / (2 * a);
    if x1 > x2 then
      Writeln('2 ', x2:0:10, ' ', x1:0:10)
    else
      Writeln('2 ', x1:0:10, ' ', x2:0:10);
  end;
end.
