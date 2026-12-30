// Идея: Readln читает строку целиком вместе с пробелами (без перевода строки),
// печатаем её символы от последнего к первому. Время O(n), память O(n), n — длина строки.
// Имя программы не string: это зарезервированное слово.
program reverse;

{$APPTYPE CONSOLE}

var
  s: string;
  i: Integer;

begin
  Readln(s);
  for i := Length(s) downto 1 do
    Write(s[i]);
  Writeln;
end.
