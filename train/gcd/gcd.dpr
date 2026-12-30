program gcd;

{$APPTYPE CONSOLE}

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Такие числа не помещаются в Integer, поэтому Int64.
var
  a, b, r: Int64;

begin
  Read(a, b);
  while b > 0 do
  begin
    r := a mod b;
    a := b;
    b := r;
  end;
  Writeln(a);
end.
