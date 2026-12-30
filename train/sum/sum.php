<?php
// Идея: числа и их сумма доходят до 2^63 - 1. В 64-битном PHP int — знаковый
// 64-битный тип (PHP_INT_MAX = 2^63 - 1), поэтому складываем без переполнения.
// Время O(1), память O(1).
list($a, $b) = array_map('intval', preg_split('/\s+/', trim(stream_get_contents(STDIN))));
echo $a + $b, "\n";
