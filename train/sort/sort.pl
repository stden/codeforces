# Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
# встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
# Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
use strict;
use warnings;

open(my $in, '<', 'sort.in') or die;
my @nums = split ' ', do { local $/; <$in> };
close($in);
my $n = $nums[0];
my @cnt = (0) x 1001;
$cnt[$nums[$_]]++ for 1 .. $n;
# ($_) x $cnt[$_] — список из $cnt[$_] копий числа $_.
my @ans = map { ($_) x $cnt[$_] } 1 .. 1000;
open(my $out, '>', 'sort.out') or die;
print $out join(' ', @ans), "\n";
close($out);
