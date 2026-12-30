// Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
// то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
// Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
// Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
// d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^31 и помещается в LongInt
// (Integer во Free Pascal 16-битный).
program prime2;

var
  p, d: LongInt;

begin
  Assign(Input, 'prime2.in');
  Reset(Input);
  Assign(Output, 'prime2.out');
  Rewrite(Output);
  Read(p);
  d := 2;
  while (d * d <= p) and (p mod d <> 0) do
    d := d + 1;
  if (p > 1) and (d * d > p) then
    Writeln('YES')
  else
    Writeln('NO');
  Close(Input);
  Close(Output);
end.
