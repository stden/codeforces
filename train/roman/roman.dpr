// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
program roman;

{$APPTYPE CONSOLE}

const
  v: array[1..13] of Integer = (1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1);
  r: array[1..13] of string = ('M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I');

var
  t, n, k, i: Integer;

begin
  Read(t);
  for k := 1 to t do
  begin
    Read(n);
    for i := 1 to 13 do
      while n >= v[i] do
      begin
        Write(r[i]);
        n := n - v[i];
      end;
    Writeln;
  end;
end.
