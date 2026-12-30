<?php
// Числа не больше 1000, поэтому сортируем подсчётом: $cnt[$v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно $cnt[$v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
$nums = array_map('intval', preg_split('/\s+/', trim(file_get_contents('sort.in'))));
$n = $nums[0];
$cnt = array_fill(0, 1001, 0);
for ($i = 1; $i <= $n; $i++) {
    $cnt[$nums[$i]]++;
}
$ans = [];
for ($v = 1; $v <= 1000; $v++) {
    for ($k = 0; $k < $cnt[$v]; $k++) {
        $ans[] = $v;
    }
}
file_put_contents('sort.out', implode(' ', $ans) . "\n");
