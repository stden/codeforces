# Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
# вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
# При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (Math::BigInt). Время O(k) умножений.
use strict;
use warnings;
use Math::BigInt;

my ($n, $m) = split ' ', do { local $/; <STDIN> };
my $k = $n < $m ? $n : $m;
my $ans = Math::BigInt->new(1);
for my $i (0 .. $k - 1) {
    $ans *= $n - $i;
}
print "$ans\n";
