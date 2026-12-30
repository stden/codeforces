// Числа не больше 1000, поэтому сортируем подсчётом: cnt[v] — сколько раз
// встретилось число v, затем выписываем каждое v от 1 до 1000 ровно cnt[v] раз.
// Сложность O(n + 1000). Ввод и вывод — файлы sort.in и sort.out.
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	f, _ := os.Open("sort.in")
	defer f.Close()
	in := bufio.NewReader(f)
	var n, v int
	fmt.Fscan(in, &n)
	var cnt [1001]int
	for i := 0; i < n; i++ {
		fmt.Fscan(in, &v)
		cnt[v]++
	}
	ans := make([]string, 0, n)
	for v = 1; v <= 1000; v++ {
		for k := 0; k < cnt[v]; k++ {
			ans = append(ans, strconv.Itoa(v))
		}
	}
	out, _ := os.Create("sort.out")
	defer out.Close()
	out.WriteString(strings.Join(ans, " ") + "\n")
}
