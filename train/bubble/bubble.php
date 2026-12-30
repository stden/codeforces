<?php
// Сортируем встроенной сортировкой sort: O(n log n). Пузырёк из условия делает до
// n(n-1)/2 ≈ 1.25·10^7 сравнений при n = 5000: тоже успел бы, но sort короче и быстрее.
$nums = array_map('intval', preg_split('/\s+/', trim(stream_get_contents(STDIN)), -1, PREG_SPLIT_NO_EMPTY));
$n = $nums[0];
$a = array_slice($nums, 1, $n);
sort($a);
echo implode(" ", $a), "\n";
