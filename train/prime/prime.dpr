// Решето Эратосфена: s[k] = True, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N): 10^7 байт. Вывод большой (5 МБ), поэтому буфер вывода 64 КБ.
program prime;

{$APPTYPE CONSOLE}

const
  MaxN = 10000000;

var
  s: array[0..MaxN] of Boolean;
  buf: array[0..65535] of Char;
  n, i, j, k: Integer;

begin
  SetTextBuf(Output, buf);
  Readln(n);
  for k := 2 to n do
    s[k] := True;
  i := 2;
  while i * i <= n do
  begin
    if s[i] then
    begin
      j := i * i;
      while j <= n do
      begin
        s[j] := False;
        j := j + i;
      end;
    end;
    i := i + 1;
  end;
  for k := 2 to n do
    if s[k] then
      if k = 2 then
        Write(k)
      else
        Write(' ', k);
  Writeln;
end.
