program decomposition;

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время O(p(N) * N), где p(30) = 5604 разложения; память O(N): глубина рекурсии не больше N.
var
  n, k: LongInt;
  a: array [1..30] of LongInt;

// s — сколько осталось набрать, m — наибольшее разрешённое слагаемое; a[1..k] — слагаемые.
procedure gen(s, m: LongInt);
var
  i, x: LongInt;
begin
  if s = 0 then
  begin
    Write(n, ' = ', a[1]);
    for i := 2 to k do
      Write(' + ', a[i]);
    Writeln;
    exit;
  end;
  if m > s then
    m := s;
  for x := m downto 1 do
  begin
    Inc(k);
    a[k] := x;
    gen(s - x, x);
    Dec(k);
  end;
end;

begin
  Read(n);
  k := 0;
  gen(n, n);
end.
