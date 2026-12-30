// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр): храним число массивом десятичных цифр (младшая первая)
// и k раз умножаем его на короткое число с переносом. Время O(k * число цифр).
program sweets;

{$APPTYPE CONSOLE}

var
  d: array [1..200] of Integer; // цифры ответа, младшая первая
  n, m, k, len, i, j, c: Integer;

begin
  Read(n, m);
  if n < m then
    k := n
  else
    k := m;
  len := 1;
  d[1] := 1;
  for i := 0 to k - 1 do
  begin
    c := 0; // перенос
    for j := 1 to len do
    begin
      c := c + d[j] * (n - i);
      d[j] := c mod 10;
      c := c div 10;
    end;
    while c > 0 do
    begin
      len := len + 1;
      d[len] := c mod 10;
      c := c div 10;
    end;
  end;
  for j := len downto 1 do
    Write(d[j]);
  Writeln;
end.
