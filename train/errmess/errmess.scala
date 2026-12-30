// Стек ожиданий: на дне END (строка должна кончиться), выше для каждой открытой "(" —
// то, что она ждёт: "|" или ")". Символ "(" допустим всегда и кладёт "|". Кроме него
// допустима только вершина стека: "|" меняет её на ")", а ")" и END снимают её;
// другой символ — ошибка "expected ( or <вершина>". Конец строки — символ END
// на позиции n + 1. Время O(n), память O(n).
object Main {
  def main(args: Array[String]): Unit = {
    val s = scala.io.StdIn.readLine().trim
    // i — номер символа (с нуля), st — стек ожиданий, вершина в голове списка.
    def go(i: Int, st: List[String]): String = {
      val c = if (i < s.length) s(i).toString else "END"
      if (c == "(") go(i + 1, "|" :: st)
      else if (c != st.head) s"at position ${i + 1}: expected ( or ${st.head}, found $c"
      else if (c == "|") go(i + 1, ")" :: st.tail)
      else if (c == "END") s"correct, length = ${s.length}"
      else go(i + 1, st.tail)
    }
    println(go(0, List("END")))
  }
}
