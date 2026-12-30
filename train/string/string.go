// Идея: ReadString читает строку целиком вместе с пробелами и переводом строки (bufio.Scanner
// не годится: он не читает строки длиннее 64 КБ). Отрезаем только перевод строки ("\n" или
// "\r\n"; пробелы в конце строки в ответе становятся ведущими) и собираем символы от
// последнего к первому. Время O(n), память O(n), n — длина строки.
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	s, _ := bufio.NewReader(os.Stdin).ReadString('\n')
	s = strings.TrimRight(s, "\r\n")
	r := make([]byte, 0, len(s))
	for i := len(s) - 1; i >= 0; i-- {
		r = append(r, s[i])
	}
	fmt.Println(string(r))
}
