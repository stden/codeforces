program tohex;

// Делим n на 16: остаток 0..15 — очередная цифра справа (Dig: цифры 0-9 и буквы A-F),
// частное переводим дальше. Цикл repeat выполняется хотя бы раз, поэтому для 0 выйдет "0".
// n до 10^18 — Int64. Время O(K * log N), K — количество чисел; читаем до конца ввода (SeekEof).
const
  Dig = '0123456789ABCDEF';

var
  n: Int64;
  s: string;

begin
  while not SeekEof do
  begin
    Read(n);
    s := '';
    repeat
      s := Dig[LongInt(n mod 16) + 1] + s;
      n := n div 16;
    until n = 0;
    Writeln(s);
  end;
end.
