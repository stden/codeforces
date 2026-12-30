package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

// Идея: рекурсивный перебор. Слагаемые пишем по невозрастанию, поэтому каждое
// разложение получается ровно один раз. Очередное слагаемое пробуем от большего
// к меньшему: так строки сразу идут от «N = N» до «N = 1 + ... + 1».
// Время O(p(N) * N), где p(30) = 5604 разложения; память O(N): глубина рекурсии не больше N.
var (
	n     int
	parts []string
	out   = bufio.NewWriter(os.Stdout)
)

// s — сколько осталось набрать, m — наибольшее разрешённое слагаемое.
func gen(s, m int) {
	if s == 0 {
		fmt.Fprintf(out, "%d = %s\n", n, strings.Join(parts, " + "))
		return
	}
	if m > s {
		m = s
	}
	for x := m; x >= 1; x-- {
		parts = append(parts, strconv.Itoa(x))
		gen(s-x, x)
		parts = parts[:len(parts)-1]
	}
}

func main() {
	defer out.Flush()
	fmt.Fscan(os.Stdin, &n)
	gen(n, n)
}
