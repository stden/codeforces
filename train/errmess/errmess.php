<?php
// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
$s = trim(stream_get_contents(STDIN));
$n = strlen($s);
$st = ["END"];
$ans = "correct, length = $n";
for ($i = 0; $i <= $n; $i++) {
    $c = $i < $n ? $s[$i] : "END";
    $top = $st[count($st) - 1];
    if ($c === "(") {
        $st[] = "|";
    } elseif ($c !== $top) {
        $ans = "at position " . ($i + 1) . ": expected ( or $top, found $c";
        break;
    } elseif ($c === "|") {
        $st[count($st) - 1] = ")";
    } else {
        array_pop($st);
    }
}
echo $ans, "\n";
