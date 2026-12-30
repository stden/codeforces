// Идея: кладём числа последовательности в хеш-таблицу map. Проверка «есть ли x
// в множестве» занимает в среднем O(1), а просмотр всей последовательности — O(n):
// n * k = 1.5 * 10^9 сравнений, долго. Время O(n + k), память O(n).
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	var n, k int
	fmt.Fscan(in, &n, &k)
	s := make(map[int]bool)
	for i := 0; i < n; i++ {
		var x int
		fmt.Fscan(in, &x)
		s[x] = true
	}
	for ; k > 0; k-- {
		var x int
		fmt.Fscan(in, &x)
		if s[x] {
			fmt.Fprintln(out, "YES")
		} else {
			fmt.Fprintln(out, "NO")
		}
	}
}
