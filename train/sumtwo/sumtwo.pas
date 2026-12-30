// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Integer в FPC 16-битный, поэтому индексы LongInt,
// а числа Int64: сумма доходит до 2·10^9 — у самой границы LongInt.
program sumtwo;

var
  a: array[1..100000] of Int64;
  x: Int64;
  n, i, j: LongInt;

begin
  Read(n, x);
  for i := 1 to n do
    Read(a[i]);
  i := 1;
  j := n;
  while (i <= j) and (a[i] + a[j] <> x) do
    if a[i] + a[j] < x then
      i := i + 1
    else
      j := j - 1;
  if i <= j then
    Writeln('YES')
  else
    Writeln('NO');
end.
