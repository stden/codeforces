// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл repeat при n = 0 выполнится один раз и даст '0'. n до 10^18 — Int64.
// Пары «n b» читаем до конца ввода (SeekEof пропускает пробелы и переводы строк).
// Время O(K * log N), K — количество строк.
program toany;

{$APPTYPE CONSOLE}

const
  DIG = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';

var
  n: Int64;
  b: Integer;
  s: string;

begin
  while not SeekEof do
  begin
    Read(n, b);
    s := '';
    repeat
      s := DIG[Integer(n mod b) + 1] + s;
      n := n div b;
    until n = 0;
    Writeln(s);
  end;
end.
