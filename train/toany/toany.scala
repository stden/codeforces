// Делим n на b: остаток — младшая цифра (10..35 пишем буквами A..Z), частное переводим дальше.
// Цикл с проверкой в конце при n = 0 выполнится один раз и даст "0". n до 10^18 — Long.
// Пары «n b» читаем до конца ввода. Время O(K * log N), K — количество строк.
object Main {
  val DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toLong)
    val ans = nums.grouped(2).map { p =>
      var n = p(0)
      val b = p(1)
      var s = ""
      do {
        s = DIG((n % b).toInt).toString + s
        n /= b
      } while (n > 0)
      s
    }
    println(ans.mkString("\n"))
  }
}
