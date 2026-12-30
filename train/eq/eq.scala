// Идея: числа вроде 0.1 хранятся в двоичной записи неточно, поэтому a + b == c может
// не выполниться для верного равенства (0.1 + 0.2 != 0.3). Сравниваем |a + b - c| с eps.
// Знаков после точки не больше 7: если a + b != c, то |a + b - c| >= 10^-7, а погрешность
// double для чисел до 1000 — около 10^-12. Поэтому eps = 10^-8 надёжно разделяет случаи.
// Время O(1), память O(1).
object Main {
  def main(args: Array[String]): Unit = {
    val Array(a, b, c) = scala.io.StdIn.readLine().trim.split("\\s+").map(_.toDouble)
    println(if (math.abs(a + b - c) < 1e-8) "YES" else "NO")
  }
}
