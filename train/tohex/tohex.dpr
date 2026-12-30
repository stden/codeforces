program tohex;

{$APPTYPE CONSOLE}

// IntToHex(n, 1) даёт запись n в шестнадцатеричной системе заглавными буквами A-F
// без ведущих нулей, для 0 — "0" (1 — наименьшее число цифр). Без встроенной функции:
// делим n на 16, остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода (SeekEof).
uses
  SysUtils;

var
  n: Int64;

begin
  while not SeekEof do
  begin
    Read(n);
    Writeln(IntToHex(n, 1));
  end;
end.
