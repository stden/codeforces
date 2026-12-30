// Сортируем пузырьком, как в условии: проходим по массиву и меняем местами соседей,
// стоящих не по порядку; после каждого прохода очередное наибольшее число встаёт на своё
// место в конце. Проходов не больше n - 1, а если за проход не было обменов, массив уже
// отсортирован. O(n^2): при n = 5000 это до n(n-1)/2 ≈ 1.25·10^7 сравнений — быстро,
// а готовой сортировки массива во Free Pascal нет.
// Числа до 10^9: 16-битного Integer мало, нужен LongInt.
program bubble;

var
  a: array[1..5000] of LongInt;
  n, i, j, t: LongInt;
  swapped: Boolean;

begin
  Read(n);
  for i := 1 to n do
    Read(a[i]);
  for i := 1 to n - 1 do
  begin
    swapped := False;
    for j := 1 to n - i do
      if a[j] > a[j + 1] then
      begin
        t := a[j];
        a[j] := a[j + 1];
        a[j + 1] := t;
        swapped := True;
      end;
    if not swapped then
      Break;
  end;
  Write(a[1]);
  for i := 2 to n do
    Write(' ', a[i]);
  Writeln;
end.
