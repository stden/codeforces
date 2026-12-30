<?php
// Идея: делаем числа последовательности ключами массива (это хеш-таблица). Проверка
// «есть ли x» (isset) занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n + k).
$nums = array_map('intval', preg_split('/\s+/', trim(stream_get_contents(STDIN)), -1, PREG_SPLIT_NO_EMPTY));
$n = $nums[0];
$s = array_flip(array_slice($nums, 2, $n));
$ans = [];
foreach (array_slice($nums, 2 + $n) as $x) {
    $ans[] = isset($s[$x]) ? "YES" : "NO";
}
echo implode("\n", $ans), "\n";
