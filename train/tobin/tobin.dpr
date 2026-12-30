program tobin;

{$APPTYPE CONSOLE}

uses
  SysUtils;

// Идея: в тестах есть число 2^63 (больше 10^18 из условия), оно не помещается в Int64,
// а беззнакового 64-битного типа в Delphi 7 нет. Поэтому храним число десятичной строкой
// и делим её на 2 столбиком: остатки — двоичные цифры справа налево; для 0 ответ '0'.
// Время O(T * log^2 N).
var
  t, i, j, d, r: Integer;
  s, q, b: string;

begin
  Readln(t);
  for i := 1 to t do
  begin
    Readln(s);
    s := Trim(s);
    b := '';
    repeat
      q := ''; // частное s / 2
      r := 0;  // остаток
      for j := 1 to Length(s) do
      begin
        d := r * 10 + Ord(s[j]) - Ord('0');
        if (q <> '') or (d >= 2) then
          q := q + Chr(Ord('0') + d div 2);
        r := d mod 2;
      end;
      b := Chr(Ord('0') + r) + b;
      s := q;
    until s = '';
    Writeln(b);
  end;
end.
