<?php
$nums = array_map('intval', preg_split('/\s+/', trim(stream_get_contents(STDIN)), -1, PREG_SPLIT_NO_EMPTY));
$t = array_shift($nums);
$ans = [];
for ($i = 0; $i < $t; $i++) {
    $n = $nums[2 * $i];
    $m = $nums[2 * $i + 1];
    // Вершины m-угольника — каждая (n / m)-я вершина n-угольника, значит, n должно делиться на m.
    $ans[] = $n % $m == 0 ? "YES" : "NO";
}
echo implode("\n", $ans), "\n";
