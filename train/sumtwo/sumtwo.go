// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a[i] + a[j] < x, то a[i] мало даже с самым большим из оставшихся — сдвигаем i.
// Если a[i] + a[j] > x, то a[j] велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a[i] + a[i]), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма до 2·10^9 помещается даже в 32-битный int.
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	in := bufio.NewReader(os.Stdin)
	var n, x int
	fmt.Fscan(in, &n, &x)
	a := make([]int, n)
	for k := range a {
		fmt.Fscan(in, &a[k])
	}
	i, j := 0, n-1
	for i <= j && a[i]+a[j] != x {
		if a[i]+a[j] < x {
			i++
		} else {
			j--
		}
	}
	if i <= j {
		fmt.Println("YES")
	} else {
		fmt.Println("NO")
	}
}
