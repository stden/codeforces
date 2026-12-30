// Идея: два указателя. i идёт с начала, j с конца массива (он отсортирован).
// Если a(i) + a(j) < x, то a(i) мало даже с самым большим из оставшихся — сдвигаем i.
// Если a(i) + a(j) > x, то a(j) велико даже с самым маленьким — сдвигаем j.
// Индексы могут совпадать (x = a(i) + a(i)), поэтому цикл идёт, пока i <= j.
// Время O(n), память O(n). Сумма доходит до 2·10^9 — у самой границы Int, поэтому Long.
object Main {
  def main(args: Array[String]): Unit = {
    val s = scala.io.Source.stdin.mkString.split("\\s+").filter(_.nonEmpty)
    val n = s(0).toInt
    val x = s(1).toLong
    val a = Array.tabulate(n)(k => s(2 + k).toLong)
    var i = 0
    var j = n - 1
    while (i <= j && a(i) + a(j) != x) {
      if (a(i) + a(j) < x) i += 1 else j -= 1
    }
    println(if (i <= j) "YES" else "NO")
  }
}
