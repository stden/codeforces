// Идея: Readln читает строку целиком вместе с пробелами (без перевода строки),
// печатаем её символы от последнего к первому. Время O(n), память O(n), n — длина строки.
// Имя программы не string: это зарезервированное слово.
program reverse;

{$H+} // string — длинная строка: длина не ограничена, а ShortString — до 255 символов

var
  s: string;
  i: LongInt;

begin
  Readln(s);
  for i := Length(s) downto 1 do
    Write(s[i]);
  Writeln;
end.
