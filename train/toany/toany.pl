# Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
# Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0".
# n до 10^18: use integer делит нацело в 64-битных целых (без него / дал бы дробь).
# Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
use strict;
use warnings;
use integer;

my @DIG = (0 .. 9, 'A' .. 'Z');
my @nums = split ' ', do { local $/; <STDIN> };
my @ans;
while (@nums) {
    my ($n, $base) = (shift @nums, shift @nums);
    my $s = '';
    do {
        $s = $DIG[$n % $base] . $s;
        $n /= $base;
    } while ($n > 0);
    push @ans, $s;
}
print join("\n", @ans), "\n";
