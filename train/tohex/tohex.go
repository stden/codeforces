package main

import (
	"bufio"
	"fmt"
	"os"
)

// Формат %X печатает n в шестнадцатеричной системе заглавными буквами A-F
// без ведущих нулей, для 0 — "0". Без встроенной функции: делим n на 16,
// остатки 0..15 (цифры 0-9 и буквы A-F) — цифры справа налево.
// Время O(K * log N), K — количество чисел; читаем числа до конца ввода.
func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	var n int64
	for {
		if _, err := fmt.Fscan(in, &n); err != nil {
			break
		}
		fmt.Fprintf(out, "%X\n", n)
	}
}
