package main

import (
	"bufio"
	"os"
	"strconv"
)

// Смотрим на многоугольник из вершины p0: диагонали p0 p[i] режут его на треугольники-«веер».
// Если точка q вне угла при p0 (правее луча p0→p1 или левее луча p0→p[n-1]) — она снаружи.
// Если внутри угла, бинпоиском по знаку векторного произведения находим угол веера
// между p[lo] и p[hi] = p[lo+1], куда попала q, и сравниваем q со стороной p[lo]p[hi]:
// снаружи, на стороне или внутри. Точка внутри треугольника, но на крайнем луче p0→p1
// или p0→p[n-1], лежит на границе. Обход заранее делаем против часовой стрелки.
// Всё в целых числах: координаты до 10^7, произведения до 8·10^14 — нужен 64-битный тип.
// Время O(N + K log N).
func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	next := func() int64 {
		sc.Scan()
		v, _ := strconv.ParseInt(sc.Text(), 10, 64)
		return v
	}
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()
	n := int(next())
	x := make([]int64, n)
	y := make([]int64, n)
	for i := 0; i < n; i++ {
		x[i] = next()
		y[i] = next()
	}
	x0, y0 := x[0], y[0]
	for i := 0; i < n; i++ { // координаты вершин относительно p0
		x[i] -= x0
		y[i] -= y0
	}
	if x[1]*y[2]-y[1]*x[2] < 0 { // обход по часовой стрелке: разворачиваем, p0 остаётся первой
		for i, j := 1, n-1; i < j; i, j = i+1, j-1 {
			x[i], x[j] = x[j], x[i]
			y[i], y[j] = y[j], y[i]
		}
	}
	for k := next(); k > 0; k-- {
		a := next() - x0 // q относительно p0
		b := next() - y0
		c1 := x[1]*b - y[1]*a     // > 0: q левее луча p0→p1
		c2 := x[n-1]*b - y[n-1]*a // < 0: q правее луча p0→p[n-1]
		if c1 < 0 || c2 > 0 {
			out.WriteString("OUTSIDE\n")
			continue
		}
		lo, hi := 1, n-1
		for hi-lo > 1 {
			mid := (lo + hi) / 2
			if x[mid]*b-y[mid]*a >= 0 {
				lo = mid
			} else {
				hi = mid
			}
		}
		c := (x[hi]-x[lo])*(b-y[lo]) - (y[hi]-y[lo])*(a-x[lo])
		if c < 0 {
			out.WriteString("OUTSIDE\n")
		} else if c == 0 || c1 == 0 || c2 == 0 {
			out.WriteString("BORDER\n")
		} else {
			out.WriteString("INSIDE\n")
		}
	}
}
