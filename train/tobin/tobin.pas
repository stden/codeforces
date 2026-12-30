program tobin;

// Идея: делим n на 2, остатки от деления — двоичные цифры справа налево; для n = 0 ответ '0'.
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в Int64,
// поэтому беззнаковый UInt64. Время O(T * log N).
var
  t, i: LongInt;
  n: UInt64;
  s: string;

begin
  Read(t);
  for i := 1 to t do
  begin
    Read(n);
    s := '';
    repeat
      if n mod 2 = 0 then
        s := '0' + s
      else
        s := '1' + s;
      n := n div 2;
    until n = 0;
    Writeln(s);
  end;
end.
