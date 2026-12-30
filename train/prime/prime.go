// Решето Эратосфена: s[k] = true, пока число k не вычеркнуто как составное; 0 и 1 не простые.
// Для каждого простого i, i * i <= N, вычёркиваем кратные i, начиная с i * i:
// меньшие кратные уже вычеркнуты меньшими простыми. Невычеркнутые числа — простые.
// Время O(N log log N), память O(N).
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	var n int
	fmt.Scan(&n)
	s := make([]bool, n+1)
	for k := 2; k <= n; k++ {
		s[k] = true
	}
	for i := 2; i*i <= n; i++ {
		if s[i] {
			for j := i * i; j <= n; j += i {
				s[j] = false
			}
		}
	}
	ans := []string{}
	for k := 2; k <= n; k++ {
		if s[k] {
			ans = append(ans, strconv.Itoa(k))
		}
	}
	fmt.Println(strings.Join(ans, " "))
}
