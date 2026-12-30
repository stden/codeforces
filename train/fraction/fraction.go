package main

import (
	"fmt"
	"strconv"
	"strings"
)

// Цепная дробь sqrt(N). r — целая часть sqrt(N); если r * r = N, дробь конечна: [r].
// Для остальных N остаток пишем как (sqrt(N) + m) / d с целыми m, d; сначала m = 0, d = 1, a = r.
// Шаг: m = d * a - m, d = (N - m * m) / d (без остатка), новый член a = (r + m) / d (целая часть).
// Период кончается первым членом, равным 2 * r. O(длины периода): при N <= 1000 до 60 шагов.
func main() {
	var n int
	fmt.Scan(&n)
	r := 0
	for (r+1)*(r+1) <= n {
		r++
	}
	if r*r == n {
		fmt.Printf("[%d]\n", r)
		return
	}
	m, d, a := 0, 1, r
	per := []string{}
	for a != 2*r {
		m = d*a - m
		d = (n - m*m) / d
		a = (r + m) / d
		per = append(per, strconv.Itoa(a))
	}
	fmt.Printf("[%d;(%s)]\n", r, strings.Join(per, ","))
}
