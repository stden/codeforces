use strict;
use warnings;

# Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
# Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
# Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
# Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
my ($n) = split ' ', do { local $/; <STDIN> };
my $r = 0;
$r++ while ($r + 1) * ($r + 1) <= $n;
if ($r * $r == $n) {
    print "[$r]\n";
    exit;
}
my ($m, $d, $a) = (0, 1, $r);
my @per;
while ($a != 2 * $r) {
    $m = $d * $a - $m;
    $d = int(($n - $m * $m) / $d);
    $a = int(($r + $m) / $d);
    push @per, $a;
}
print "[$r;(", join(',', @per), ")]\n";
