package main

import "fmt"

// Алгоритм Евклида: НОД(a, b) = НОД(b, a mod b), а НОД(a, 0) = a.
// За два шага остаток уменьшается хотя бы вдвое, поэтому шагов O(log min(a, b)),
// для чисел до 10^18 — не больше сотни. Тип int64: int на 32-битной системе не вмещает 10^18.
func main() {
	var a, b int64
	fmt.Scan(&a, &b)
	for b > 0 {
		a, b = b, a%b
	}
	fmt.Println(a)
}
