# Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
# то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
# допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
# другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
# на позиции n + 1. Время O(n), память O(n).
use strict;
use warnings;

my $s = join '', <STDIN>;
$s =~ s/\s+//g;
my $n = length $s;
my @st = ('END');
my $ans = "correct, length = $n";
for my $i (1 .. $n + 1) {
    my $c = $i <= $n ? substr($s, $i - 1, 1) : 'END';
    if ($c eq '(') {
        push @st, '|';
    } elsif ($c ne $st[-1]) {
        $ans = "at position $i: expected ( or $st[-1], found $c";
        last;
    } elsif ($c eq '|') {
        $st[-1] = ')';
    } else {
        pop @st;
    }
}
print "$ans\n";
