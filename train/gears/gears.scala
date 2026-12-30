// Идея: зелёный зубец k-й шестерёнки касается оси в моменты t, где t % a(k) == b(k).
// Перебираем только моменты касания первой шестерёнки: b(0), b(0) + a(0), b(0) + 2 a(0), ...
// Первый момент, подходящий всем шестерёнкам, и есть ответ. Ответ меньше
// НОК(a) <= 50 * 49 * 47 * 43 = 4 951 450, поэтому хватает 32-битного Int.
// Шагов не больше НОК(a) / a(0) <= 115 150. Время O(N * НОК(a) / a(0)), память O(N).
object Main {
  def main(args: Array[String]): Unit = {
    val nums = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty).map(_.toInt)
    val n = nums(0)
    val a = nums.slice(1, 1 + n)
    val b = nums.slice(1 + n, 1 + 2 * n)
    var t = b(0)
    while ((0 until n).exists(k => t % a(k) != b(k))) t += a(0)
    println(t)
  }
}
