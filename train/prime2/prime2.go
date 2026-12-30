// Пробуем делители d = 2, 3, ... пока d * d <= p: если у p есть делитель, кроме 1 и p,
// то найдётся и делитель не больше sqrt(p). Цикл остановился с d * d > p — делителей нет.
// Единица не простая. Ввод и вывод через файлы prime2.in и prime2.out, как в условии.
// Время O(sqrt(p)): не больше 31 622 шагов при p <= 10^9; память O(1).
// d не больше 31 623, поэтому d * d <= 1 000 014 129 < 2^31 и помещается даже в 32-битный int.
package main

import (
	"fmt"
	"os"
)

func main() {
	in, _ := os.Open("prime2.in")
	defer in.Close()
	var p int
	fmt.Fscan(in, &p)
	d := 2
	for d*d <= p && p%d != 0 {
		d++
	}
	out, _ := os.Create("prime2.out")
	defer out.Close()
	if p > 1 && d*d > p {
		fmt.Fprintln(out, "YES")
	} else {
		fmt.Fprintln(out, "NO")
	}
}
