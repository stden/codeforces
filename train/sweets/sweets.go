// Будет съедено k = min(N, M) конфет, и порядок важен: первую конфету можно выбрать N способами,
// вторую N - 1, ..., k-ю N - k + 1. Ответ — произведение N * (N - 1) * ... * (N - k + 1).
// При N = M = 100 это 100! (158 цифр), поэтому нужны длинные числа (math/big). Время O(k) умножений.
package main

import (
	"fmt"
	"math/big"
)

func main() {
	var n, m int64
	fmt.Scan(&n, &m)
	ans := big.NewInt(1)
	for i := int64(0); i < n && i < m; i++ {
		ans.Mul(ans, big.NewInt(n-i))
	}
	fmt.Println(ans)
}
