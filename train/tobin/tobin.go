package main

import (
	"bufio"
	"fmt"
	"os"
)

// Идея: формат %b даёт запись n в двоичной системе без ведущих нулей, для 0 — "0".
// В тестах есть n = 2^63 (больше 10^18 из условия), оно не помещается в int64, поэтому uint64.
// Время O(T * log N).
func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	var t int
	fmt.Fscan(in, &t)
	for ; t > 0; t-- {
		var n uint64
		fmt.Fscan(in, &n)
		fmt.Fprintf(out, "%b\n", n)
	}
}
