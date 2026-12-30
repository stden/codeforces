// Идея: сортируем числа последовательности вставками (n <= 5000, так что O(n^2) хватает),
// затем каждый запрос ищем бинарным поиском за O(log n). Просмотр всей последовательности
// на каждый запрос — n * k = 1.5 * 10^9 сравнений, долго. Время O(n^2 + k log n), память O(n).
// Числа до 10^9: 16-битного Integer мало, нужен LongInt.
program find;

var
  a: array[1..5000] of LongInt;
  n, k, i, j, x, l, r, m: LongInt;

begin
  Read(n, k);
  for i := 1 to n do
    Read(a[i]);
  // Сортировка вставками: a[i] сдвигаем влево, пока слева большие числа.
  for i := 2 to n do
  begin
    x := a[i];
    j := i - 1;
    while (j > 0) and (a[j] > x) do
    begin
      a[j + 1] := a[j];
      j := j - 1;
    end;
    a[j + 1] := x;
  end;
  for i := 1 to k do
  begin
    Read(x);
    // Ищем первое место l, где a[l] >= x.
    l := 1;
    r := n;
    while l < r do
    begin
      m := (l + r) div 2;
      if a[m] < x then
        l := m + 1
      else
        r := m;
    end;
    if a[l] = x then
      Writeln('YES')
    else
      Writeln('NO');
  end;
end.
