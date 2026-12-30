// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
program errmess;

{$APPTYPE CONSOLE}

var
  s, c: string;
  st: array[1..100] of string; // стек ожиданий, вершина st[k]
  i, k: Integer;

begin
  Readln(s);
  k := 1;
  st[1] := 'END';
  for i := 1 to Length(s) + 1 do
  begin
    if i <= Length(s) then
      c := s[i]
    else
      c := 'END';
    if c = '(' then
    begin
      Inc(k);
      st[k] := '|';
    end
    else if c <> st[k] then
    begin
      Writeln('at position ', i, ': expected ( or ', st[k], ', found ', c);
      Exit;
    end
    else if c = '|' then
      st[k] := ')'
    else
      Dec(k);
  end;
  Writeln('correct, length = ', Length(s));
end.
