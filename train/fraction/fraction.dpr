program fraction;

{$APPTYPE CONSOLE}

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
var
  n, r, m, d, a: Integer;

begin
  Read(n);
  r := 0;
  while (r + 1) * (r + 1) <= n do
    Inc(r);
  if r * r = n then
    Writeln('[', r, ']')
  else
  begin
    Write('[', r, ';(');
    m := 0;
    d := 1;
    a := r;
    while a <> 2 * r do
    begin
      m := d * a - m;
      d := (n - m * m) div d;
      a := (r + m) div d;
      Write(a);
      if a <> 2 * r then
        Write(',');
    end;
    Writeln(')]');
  end;
end.
