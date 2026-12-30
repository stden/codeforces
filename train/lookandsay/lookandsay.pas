program lookandsay;

{$H+} // string — длинная строка: член до 5162 цифр, а ShortString — до 255 символов

var
  s, t, d: string;
  x, n, k, i, j: LongInt;

begin
  Read(x, n);
  Str(x, s);
  // Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
  // и для каждой группы пишем её длину, затем саму цифру.
  // Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
  // Сложность O(суммарной длины всех членов).
  Writeln(s);
  for k := 2 to n do
  begin
    t := '';
    i := 1;
    while i <= Length(s) do
    begin
      j := i;
      while (j <= Length(s)) and (s[j] = s[i]) do
        Inc(j);
      Str(j - i, d);
      t := t + d + s[i]; // группа s[i..j-1]: длина и цифра
      i := j;
    end;
    s := t;
    Writeln(s);
  end;
end.
