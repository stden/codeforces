use strict;
use warnings;
use Math::BigInt;

# Идея: as_bin даёт "0b" и запись числа в двоичной системе без ведущих нулей (для 0 — "0b0"),
# "0b" отрезаем. В тестах есть 2^63: Math::BigInt хранит его точно при любой разрядности Perl.
# Время O(T * log N).
my @nums = split ' ', do { local $/; <STDIN> };
my $t = shift @nums;
print join("\n", map { substr(Math::BigInt->new($_)->as_bin, 2) } @nums[0 .. $t - 1]), "\n";
