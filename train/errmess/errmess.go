// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
package main

import "fmt"

func main() {
	var s string
	fmt.Scan(&s)
	st := []string{"END"}
	for i := 0; i <= len(s); i++ {
		c := "END"
		if i < len(s) {
			c = s[i : i+1]
		}
		top := st[len(st)-1]
		switch {
		case c == "(":
			st = append(st, "|")
		case c != top:
			fmt.Printf("at position %d: expected ( or %s, found %s\n", i+1, top, c)
			return
		case c == "|":
			st[len(st)-1] = ")"
		default:
			st = st[:len(st)-1]
		}
	}
	fmt.Printf("correct, length = %d\n", len(s))
}
