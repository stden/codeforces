package main

import (
	"bufio"
	"bytes"
	"fmt"
	"os"
)

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	var s string
	var n int
	fmt.Fscan(in, &s, &n)
	// Следующий член — «прочтение» предыдущего: идём по группам одинаковых цифр подряд
	// и для каждой группы пишем её длину, затем саму цифру.
	// Длина члена растёт примерно в 1.3 раза за шаг, 30-й член — до 5162 цифр.
	// Сложность O(суммарной длины всех членов).
	fmt.Fprintln(out, s)
	for k := 1; k < n; k++ {
		var t bytes.Buffer
		i := 0
		for i < len(s) {
			j := i
			for j < len(s) && s[j] == s[i] {
				j++
			}
			fmt.Fprintf(&t, "%d%c", j-i, s[i]) // группа s[i..j-1]: длина и цифра
			i = j
		}
		s = t.String()
		fmt.Fprintln(out, s)
	}
}
