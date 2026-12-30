// Многоугольник простой, поэтому он выпуклый, если во всех вершинах он поворачивает
// в одну сторону. Поворот в вершине b между рёбрами a->b и b->c — знак векторного
// произведения (b - a) x (c - b): плюс — налево, минус — направо, ноль — три точки
// на одной прямой, такой поворот пропускаем. Вершины обходим по кругу. Ответ NO,
// если встретились повороты в обе стороны. Время O(n), память O(n).
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	f, _ := os.Open("polygon.in")
	defer f.Close()
	in := bufio.NewReader(f)
	var n int
	fmt.Fscan(in, &n)
	x := make([]int64, n)
	y := make([]int64, n)
	for i := 0; i < n; i++ {
		fmt.Fscan(in, &x[i], &y[i])
	}
	left, right := false, false
	for i := 0; i < n; i++ {
		j, k := (i+1)%n, (i+2)%n
		// Векторное произведение рёбер i->j и j->k: поворот в вершине j.
		cr := (x[j]-x[i])*(y[k]-y[j]) - (y[j]-y[i])*(x[k]-x[j])
		if cr > 0 {
			left = true
		}
		if cr < 0 {
			right = true
		}
	}
	out, _ := os.Create("polygon.out")
	defer out.Close()
	if left && right {
		fmt.Fprintln(out, "NO")
	} else {
		fmt.Fprintln(out, "YES")
	}
}
