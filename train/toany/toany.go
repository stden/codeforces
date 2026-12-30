// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — int64.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
package main

import (
	"bufio"
	"fmt"
	"os"
)

const DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	var n, b int64
	for {
		if _, err := fmt.Fscan(in, &n, &b); err != nil {
			break
		}
		s := ""
		for {
			s = string(DIG[n%b]) + s
			n /= b
			if n == 0 {
				break
			}
		}
		fmt.Fprintln(out, s)
	}
}
