<?php
// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0".
// n до 10^18: intdiv делит нацело, а / дал бы неточное дробное число.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
$DIG = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';
$nums = array_map('intval', preg_split('/\s+/', trim(stream_get_contents(STDIN)), -1, PREG_SPLIT_NO_EMPTY));
$ans = [];
for ($i = 0; $i + 1 < count($nums); $i += 2) {
    $n = $nums[$i];
    $b = $nums[$i + 1];
    $s = '';
    do {
        $s = $DIG[$n % $b] . $s;
        $n = intdiv($n, $b);
    } while ($n > 0);
    $ans[] = $s;
}
echo implode("\n", $ans), "\n";
