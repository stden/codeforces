// Запишем w в уравновешенной троичной системе (цифры -1, 0, 1). От лёгкой гирьки
// к тяжёлым смотрим на остаток w от деления на 3: 1 — гирька на правую чашу, предмету
// остаётся w - 1; 2 — гирька на левую чашу к предмету, там уже w + 1; 0 — гирька не нужна.
// Теперь w делится на 3: делим и берём следующую гирьку, она в 3 раза тяжелее.
// Время O(log w), не больше 20 шагов; хватит 32-битного целого: w + 1 < 2^31.
program balance;

{$APPTYPE CONSOLE}

var
  w, k: Integer;
  s, left, right: string;

begin
  Read(w);
  left := '';
  right := '';
  k := 1;
  while w > 0 do
  begin
    Str(k, s);
    if w mod 3 = 1 then
    begin
      right := right + s + ' ';
      w := w - 1;
    end
    else if w mod 3 = 2 then
    begin
      left := left + s + ' ';
      w := w + 1;
    end;
    w := w div 3;
    k := k + 1;
  end;
  Writeln(left);
  Writeln(right);
end.
