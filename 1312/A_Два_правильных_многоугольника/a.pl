use strict;
use warnings;

my @nums = split ' ', do { local $/; <STDIN> };
my $t = shift @nums;
my @ans;
for (1 .. $t) {
    my ($n, $m) = (shift @nums, shift @nums);
    # Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    push @ans, $n % $m == 0 ? "YES" : "NO";
}
print join("\n", @ans), "\n";
