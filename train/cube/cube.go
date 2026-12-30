// Ход ставит одну из нулевых координат в единицу, то есть добавляет бит к номеру вершины.
// Значит, в вершину v можно прийти только из v без одного бита, а у такой вершины номер меньше.
// f[v] — лучшая сумма на пути из 0 в v; считаем вершины по возрастанию номера.
// Сложность O(2^N * N), память O(2^N).
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	in := bufio.NewReader(os.Stdin)
	var n uint // сдвиг на беззнаковое число: Go до версии 1.13 не сдвигает на int
	fmt.Fscan(in, &n)
	m := 1 << n
	c := make([]int, m)
	for v := range c {
		fmt.Fscan(in, &c[v])
	}
	f := make([]int, m)
	f[0] = c[0]
	for v := 1; v < m; v++ {
		best := 0
		for j := uint(0); j < n; j++ {
			if v&(1<<j) != 0 && f[v^(1<<j)] > best {
				best = f[v^(1<<j)]
			}
		}
		f[v] = c[v] + best
	}
	fmt.Println(f[m-1])
}
