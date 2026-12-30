// Жадно: пока n не ноль, берём из таблицы наибольшее значение, не большее n,
// дописываем его запись и вычитаем его из n. Кроме семи цифр в таблице есть
// пары с вычитанием (CM, CD, XC, XL, IX, IV), поэтому четырёх одинаковых
// цифр подряд и запрещённых сочетаний (VIV, VV, ...) не бывает.
// Сложность O(T * 14): запись числа до 3000 не длиннее 14 символов.
object Main {
  def main(args: Array[String]): Unit = {
    val table = Seq(1000 -> "M", 900 -> "CM", 500 -> "D", 400 -> "CD", 100 -> "C", 90 -> "XC",
      50 -> "L", 40 -> "XL", 10 -> "X", 9 -> "IX", 5 -> "V", 4 -> "IV", 1 -> "I")
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val ans = new StringBuilder
    for (k <- 1 to nums(0)) {
      var n = nums(k)
      for ((v, r) <- table)
        while (n >= v) {
          ans.append(r)
          n -= v
        }
      ans.append('\n')
    }
    print(ans)
  }
}
