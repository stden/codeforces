package main

import (
	"fmt"
	"math"
)

// Идея: у a, b, c не больше 3 знаков после точки, поэтому после умножения на 1000
// (с округлением до ближайшего: в double 4096.289 * 1000 = 4096288.99999...)
// они становятся целыми, а корни не меняются. Тогда D = b^2 - 4ac — точное целое
// до 5*10^14 (int64), и случаи D < 0, D = 0, D > 0 различаются без погрешности.
// Случаи: a = b = 0 — x любое (c = 0) или корней нет; a = 0 — один корень -c/b;
// иначе по знаку D: 0, 1 или 2 корня (-b ± sqrt(D)) / 2a в порядке возрастания.
// Время O(1), память O(1).
func main() {
	var x, y, z float64
	fmt.Scan(&x, &y, &z)
	a, b, c := int64(math.Round(x*1000)), int64(math.Round(y*1000)), int64(math.Round(z*1000))
	d := b*b - 4*a*c
	switch {
	case a == 0 && b == 0:
		if c == 0 {
			fmt.Println(-1)
		} else {
			fmt.Println(0)
		}
	case a == 0:
		fmt.Printf("1 %.10f\n", float64(-c)/float64(b))
	case d < 0:
		fmt.Println(0)
	case d == 0:
		fmt.Printf("1 %.10f\n", float64(-b)/float64(2*a))
	default:
		x1 := (float64(-b) - math.Sqrt(float64(d))) / float64(2*a)
		x2 := (float64(-b) + math.Sqrt(float64(d))) / float64(2*a)
		fmt.Printf("2 %.10f %.10f\n", math.Min(x1, x2), math.Max(x1, x2))
	}
}
