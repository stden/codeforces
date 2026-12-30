# Сортируем встроенной сортировкой sort: O(n log n). Пузырёк из условия делает до
# n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: в Perl это около 2 секунд, на грани лимита.
# Без блока { $a <=> $b } sort сравнивал бы числа как строки ("10" lt "9").
use strict;
use warnings;

my @nums = split ' ', do { local $/; <STDIN> };
my $n = $nums[0];
print join(" ", sort { $a <=> $b } @nums[1 .. $n]), "\n";
