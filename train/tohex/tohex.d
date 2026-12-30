import std.stdio, std.conv, std.array;

// writefln("%X", n) печатает n в шестнадцатеричной системе заглавными буквами A-F
// без ведущих нулей, для 0 — "0". Без встроенной функции: делим n на 16,
// остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
void main() {
    foreach (line; stdin.byLine)
        foreach (w; line.split)
            writefln("%X", w.to!long);
}
