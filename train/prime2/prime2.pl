# Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
# то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
# Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
# Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
use strict;
use warnings;

open(my $in, '<', 'prime2.in') or die;
my $p = int(<$in>);
close($in);
my $d = 2;
$d++ while $d * $d <= $p && $p % $d != 0;
open(my $out, '>', 'prime2.out') or die;
print $out ($p > 1 && $d * $d > $p ? "YES" : "NO"), "\n";
close($out);
