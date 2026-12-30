// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
fun main() {
    val s = readLine()!!.trim()
    val st = mutableListOf("END") // вершина стека — последний элемент
    for (i in 0..s.length) {
        val c = if (i < s.length) s[i].toString() else "END"
        when {
            c == "(" -> st.add("|")
            c != st.last() -> {
                println("at position ${i + 1}: expected ( or ${st.last()}, found $c")
                return
            }
            c == "|" -> st[st.lastIndex] = ")"
            else -> st.removeAt(st.lastIndex)
        }
    }
    println("correct, length = ${s.length}")
}
